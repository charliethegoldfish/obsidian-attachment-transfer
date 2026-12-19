import os
import re

from config import ATTACHMENT_REGEX
from file_operation_functions import is_valid_folder

def get_all_attachment_embeds(root_notes_path: str, verbose: bool) -> list[str]:
	notes_folder_path = os.path.abspath(root_notes_path)

	if not is_valid_folder(notes_folder_path):
		raise RuntimeError("Note source folder doesn't exist!")

	return get_attachment_embeds(notes_folder_path, verbose)



def get_attachment_embeds(folder_path: str, verbose: bool) -> list[str]:
	if verbose:
		print('Searching notes folder')

	attachment_embeds = []
	contents = os.listdir(folder_path)
	for content in contents:
		path = os.path.join(folder_path, content)

		if os.path.isfile(path):
			if verbose:
				print(f'Found file: "{content}')
			attachment_embeds.extend(get_attachments_from_file(path, verbose))
		else:
			attachment_embeds.extend(get_attachment_embeds(path, verbose))

	return attachment_embeds

def get_contents_from_file(file_path: str, verbose: bool) -> str:
	content = ""
	with open(file_path, 'r') as f:
		content = f.read()
	return content

def get_attachments_from_file(file_path: str, verbose: bool) -> list[str]:
	file_contents = get_contents_from_file(file_path, verbose)
	attachments = re.findall(ATTACHMENT_REGEX, file_contents)
	return attachments
