import os
import argparse
import aiofiles
from typing import Optional

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None

try:
    from gtts import gTTS
except ImportError:
    gTTS = None

try:
    import edge_tts
    import asyncio
except ImportError:
    edge_tts = None


class TextToAudioConverter:
    def __init__(self, method: str = 'pyttsx3', language: str = 'en'):
        self.method = method
        self.language = language
        self._validate_method()

    def _validate_method(self):
        available_methods = {
            'pyttsx3': pyttsx3 is not None,
            'gtts': gTTS is not None,
            'edge_tts': edge_tts is not None
        }

        if not available_methods.get(self.method, False):
            raise ImportError(f"{self.method} library is not installed. "
                              f"Please install it using pip install {self.method}")

    def convert_text_to_audio(
        self,
        text: str,
        output_file: Optional[str] = None,
        voice_name: Optional[str] = None
    ) -> str:
        if not output_file:
            output_file = f"output_{self.method}_{hash(text)}.mp3"

        os.makedirs(os.path.dirname(output_file) or '.', exist_ok=True)

        if self.method == 'pyttsx3':
            return self._convert_with_pyttsx3(text, output_file, voice_name)
        elif self.method == 'gtts':
            return self._convert_with_gtts(text, output_file)
        elif self.method == 'edge_tts':
            return asyncio.run(self._convert_with_edge_tts(text, output_file, voice_name))
        else:
            raise ValueError(f"Unsupported TTS method: {self.method}")

    def _convert_with_pyttsx3(
        self,
        text: str,
        output_file: str,
        voice_name: Optional[str] = None
    ) -> str:
        """
        Convert text to audio using pyttsx3.

        :param text: Text to convert
        :param output_file: Output audio file path
        :param voice_name: Optional voice name
        :return: Path to the generated audio file
        """
        engine = pyttsx3.init()

        # Set voice if specified
        if voice_name:
            voices = engine.getProperty('voices')
            for voice in voices:
                if voice_name.lower() in voice.name.lower():
                    engine.setProperty('voice', voice.id)
                    break

        engine.save_to_file(text, output_file)
        engine.runAndWait()
        return output_file

    def _convert_with_gtts(self, text: str, output_file: str) -> str:
        """
        Convert text to audio using Google Text-to-Speech.

        :param text: Text to convert
        :param output_file: Output audio file path
        :return: Path to the generated audio file
        """
        tts = gTTS(text=text, lang=self.language)
        tts.save(output_file)
        return output_file

    async def _convert_with_edge_tts(
        self,
        text: str,
        output_file: str,
        voice_name: Optional[str] = None
    ) -> str:
        """
        Convert text to audio using Microsoft Edge TTS.

        :param text: Text to convert
        :param output_file: Output audio file path
        :param voice_name: Optional voice name
        :return: Path to the generated audio file
        """
        # Use a default voice if not specified
        voice = voice_name or "en-US-AriaNeural"

        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_file)
        return output_file
    
    async def _parsing_file_to_string(
        self,
        filePath: str
    ) -> str:
        """
        Convert File in .txt format into str
        
        :param filePath: path of the txt file
        """
        async with aiofiles.open(filePath, mode='r', encoding='utf-8') as file:
            content = await file.read()
            # content = "".join(content.split())
        return content
        

def main():
    # Command-line argument parsing
    parser = argparse.ArgumentParser(description='Convert text to audio')
    parser.add_argument(
        'text',
        nargs='?',
        type=str,
        help='Text to convert to audio (optional if --textFile is provided)',
    )
    parser.add_argument(
        '--method',
        choices=['pyttsx3', 'gtts', 'edge_tts'],
        default='pyttsx3',
        help='TTS method to use (default: pyttsx3)'
    )
    parser.add_argument(
        '--output',
        type=str,
        help='Output audio file path (optional)'
    )
    parser.add_argument(
        '--language',
        type=str,
        default='en',
        help='Language code for TTS (default: en)'
    )
    parser.add_argument(
        '--voice',
        type=str,
        help='Specific voice name (optional)'
    )
    parser.add_argument(
        '--textFile',
        type=str,
        help='Path to a .txt file containing text to convert to audio'
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.text and not args.textFile:
        parser.error("Either 'text' or '--textFile' must be provided.")

    # Create converter instance
    converter = TextToAudioConverter(method=args.method, language=args.language)

    # Read text from file if provided
    textConsume = args.text
    if args.textFile:
        try:
            # Use asynchronous method if needed
            textConsume = asyncio.run(converter._parsing_file_to_string(args.textFile))
        except Exception as e:
            print(f"Error reading text file: {e}")
            return

    # Convert text to audio
    try:
        output_file = converter.convert_text_to_audio(
            text=textConsume,
            output_file=args.output,
            voice_name=args.voice
        )
        print(f"Audio generated successfully: {output_file}")
    except Exception as e:
        print(f"Error generating audio: {e}")


if __name__ == '__main__':
    main()
