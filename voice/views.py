from django.shortcuts import render
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import TextToVoiceForm, VoiceToVoiceForm
import os, uuid
from TTS.api import TTS
from pydub import AudioSegment
from gtts import gTTS
import whisper


WHISPER_MODEL = whisper.load_model("base")


TTS_MODELS = {
    'female_1': ('tts_models/en/ljspeech/tacotron2-DDC', None),
    'female_2': ('tts_models/en/ljspeech/glow-tts', None),
    'male_1': ('tts_models/en/vctk/vits', 'p225'),
    'male_2': ('tts_models/en/vctk/tacotron2-DDC', 'p226'),
    'robotic': ('tts_models/en/ek1/tacotron2', None),
    'narrator': ('tts_models/en/multi-dataset/tortoise-v2', None),
}

LOADED_TTS = {}   # cache TTS models


def get_tts_model(model_name):
    if model_name not in LOADED_TTS:
        LOADED_TTS[model_name] = TTS(model_name)
    return LOADED_TTS[model_name]


@login_required
def text_to_voice_view(request):
    audio_url = None

    if request.method == 'POST':
        form = TextToVoiceForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data['text']
            voice_type = form.cleaned_data['voice_type']

            filename = f"{uuid.uuid4()}.wav"
            filepath = os.path.join(settings.MEDIA_ROOT, filename)
            os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

            try:
                model_name, speaker = TTS_MODELS.get(voice_type)
                tts = get_tts_model(model_name)

                if speaker:
                    tts.tts_to_file(text=text, file_path=filepath, speaker=speaker)
                else:
                    tts.tts_to_file(text=text, file_path=filepath)

                audio_url = settings.MEDIA_URL + filename
                messages.success(request, f"Generated voice using {voice_type}!")

            except Exception as e:
                print("TTS ERROR:", e)

                # fallback to gTTS
                mp3_path = filepath.replace(".wav", ".mp3")
                tts = gTTS(text=text, lang='en')
                tts.save(mp3_path)

                audio_url = settings.MEDIA_URL + os.path.basename(mp3_path)
                messages.warning(request, "Coqui TTS failed. Using fallback voice.")

    else:
        form = TextToVoiceForm()

    return render(request, 'text_to_voice.html', {
        'form': form,
        'audio_url': audio_url,
    })


@login_required
def voice_to_voice_view(request):
    converted_url = None

    if request.method == 'POST':
        form = VoiceToVoiceForm(request.POST, request.FILES)

        if form.is_valid():
            voice_type = form.cleaned_data['voice_type']
            audio_file = request.FILES.get('audio_file')

            if not audio_file:
                messages.error(request, "No audio file received!")
                return render(request, 'voice_to_voice.html', {
                    'form': form,
                    'converted_url': None,
                })

            # Saving input file
            input_filename = f"{uuid.uuid4()}_{audio_file.name}"
            input_path = os.path.join(settings.MEDIA_ROOT, input_filename)

            with open(input_path, 'wb+') as f:
                for chunk in audio_file.chunks():
                    f.write(chunk)

            # Speech → Text (Whisper)
            try:
                result = WHISPER_MODEL.transcribe(input_path)
                text = result.get("text", "").strip()

                if not text:
                    text = "I could not understand the speech clearly."

            except Exception as e:
                print("WHISPER ERROR:", e)
                messages.error(request, "Speech recognition failed.")
                text = "Speech recognition failed."

            # Text → Selected Voice
            model_name, speaker = TTS_MODELS.get(voice_type)
            tts = get_tts_model(model_name)

            output_filename = f"converted_{uuid.uuid4()}.wav"
            output_path = os.path.join(settings.MEDIA_ROOT, output_filename)

            try:
                if speaker:
                    tts.tts_to_file(text=text, file_path=output_path, speaker=speaker)
                else:
                    tts.tts_to_file(text=text, file_path=output_path)

            except Exception as e:
                print("TTS ERROR:", e)
                # fallback gTTS
                fallback_mp3 = f"{uuid.uuid4()}.mp3"
                fallback_path = os.path.join(settings.MEDIA_ROOT, fallback_mp3)
                gTTS(text=text, lang='en').save(fallback_path)
                converted_url = settings.MEDIA_URL + fallback_mp3

                return render(request, 'voice_to_voice.html', {
                    'form': form,
                    'converted_url': converted_url,
                })

            # Convert to MP3
            mp3_filename = f"{uuid.uuid4()}.mp3"
            mp3_path = os.path.join(settings.MEDIA_ROOT, mp3_filename)

            sound = AudioSegment.from_wav(output_path)
            sound.export(mp3_path, format="mp3")

            os.remove(output_path)
            converted_url = settings.MEDIA_URL + mp3_filename

    else:
        form = VoiceToVoiceForm()

    return render(request, 'voice_to_voice.html', {
        'form': form,
        'converted_url': converted_url,
    })
