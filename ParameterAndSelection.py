import argparse
import torch
import os
import onnxruntime as ort
from pathlib import Path
import shutil

# select style model
frame_dir = 'frames'
shutil.rmtree(frame_dir, ignore_errors=True)
os.makedirs(frame_dir, exist_ok=True)

def get_style_model():
    resources = 'resources'
    onnx = 'onnx'
    styles = ['AnimeGANv3_Hayao_36', 'animeganv3_H40_model', 'animeganv3_H64_model0', 'AnimeGANv3_JP_face_v1.0',
              'AnimeGANv3_PortraitSketch_25', 'AnimeGANv3_Shinkai_37', 'AnimeGANv3_Shinkai_40', 'AnimeGANv3_tiny_Cute']
    # select style model
    print(f'Available styles to set: (default: {styles[0]})')
    for idx, key in enumerate(styles, start=1):
        print(f'{idx}. {key}')

    selections = input('Enter the numbers of the styles you want to set (e.g. 1 8): ')
    indexes = [int(i) for i in selections.split() if i.isdigit()]

    if (len(selections) > 0 and int(selections[0]) > 0 and int(selections[0]) <= len(styles)):
        for i in indexes:
            if 1 <= i <= len(styles):
                key = styles[i - 1]
                value = f'{resources}\{key}.onnx'
                # print(f'Selected style model: {value}')
                return value
    else:
        print(f'Selected style model default: {styles[0]}')
        return f'{resources}/{styles[0]}.onnx'


def main():
    parser = argparse.ArgumentParser(description='Demo script with multiple parameters')

    # Define parameters
    parser.add_argument('-i', '--input', help='Input video file')
    parser.add_argument('-fd', '--frames_dir', default='frames', help='Extract frames from video directory')
    parser.add_argument('-fo', '--frames_out_dir', default='frames_out', help='Stylize frames directory')
    # parser.add_argument('-s', '--style',default='AnimeGANv3_Hayao_36.onnx', help='Style model path')
    parser.add_argument('-d', '--device', default='cpu', help='Device to use (cpu or gpu cuda)')
    parser.add_argument('-f', '--fps', type=int, help='fps of output video')
    parser.add_argument('-o', '--output', help='Output video file')

    # Parse the arguments
    args = parser.parse_args()

    if (args.input is None):
        print('Error: Input video URL is required.')
        return
    input_path = Path(args.input).parent.resolve()
    input_name = Path(args.input).stem
    input_ext = Path(args.input).suffix

    # get selected style model
    selected_style = get_style_model()

    # check fps
    if (args.fps is None):
        args.fps = 25

    # check output video
    if (args.output is None):
        args.output = f'{input_path}\{input_name}_style{input_ext}'

    # Access parameters
    print(f'input: {args.input}')
    print(f'frames_dir: {args.frames_dir}')
    print(f'frames_out_dir: {args.frames_out_dir}')
    # print(f'style: {resources}/{args.style}')
    print(f'device: {args.device}')
    print(f'fps: {args.fps}')
    print(f'output: {args.output}')
    print(f'Selected style model: {selected_style}')


    # print(ort.get_device())
    # print(ort.get_available_providers())
    # session = ort.InferenceSession('AnimeGANv3_Hayao_36.onnx', providers=['CUDAExecutionProvider', 'CPUExecutionProvider'])
    # print(session)
if __name__ == '__main__':
    main()

# python ParameterAndSelection.py --host google.com --count 10 --timeout 3
