import os

from config import DEFAULT_OUTPUT

def is_valid_folder(path):
	if os.path.exists(path) and os.path.isdir(path):
		return True
	return False

def get_output_path(output_arg: str|None) -> str:
	output = DEFAULT_OUTPUT
	if output_arg != None:
		output = output_arg
	output_path = os.path.abspath(output)

	if not is_valid_folder(output_path):
		raise RuntimeError(f"Output path '{output_path}' is not a valid folder!")

	return output_path

def get_source_path(source: str) -> str:
	source_path = os.path.abspath(source)
	if not is_valid_folder(source_path):
		raise RuntimeError(f'Source path {source_path} is not a valid folder!')
	return source_path