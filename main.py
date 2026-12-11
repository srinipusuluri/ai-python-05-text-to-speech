#!pip install gTTS  # remove comment to install in case you get an error
from gtts import gTTS  # External library: Google Text-to-Speech
text = input("Enter text to speak: ")  # Read the sentence
speech = gTTS(text=text, lang="en")  # Create speech audio
speech.save("speech.mp3")  # Save audio to an MP3 file
print("Saved speech.mp3")  # Confirm the output
from IPython.display import Audio, display  # Colab/Jupyter display tools
display(Audio("speech.mp3"))  # Play the generated audio
