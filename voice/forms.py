from django import forms

VOICE_CHOICES = [
    ('female_1', 'Female Voice 1'),
    ('female_2', 'Female Voice 2'),
    ('male_1', 'Male Voice 1'),
    ('male_2', 'Male Voice 2'),
    ('robotic', 'Robot Voice'),
    ('narrator', 'Narrator Voice'),
]

class TextToVoiceForm(forms.Form):
    text = forms.CharField(widget=forms.Textarea, label='Enter Text')
    voice_type = forms.ChoiceField(choices=VOICE_CHOICES, label='Voice Type')

class VoiceToVoiceForm(forms.Form):
    audio_file = forms.FileField(label='Upload Audio', required=False)
    voice_type = forms.ChoiceField(choices=VOICE_CHOICES, label='Target Voice')
