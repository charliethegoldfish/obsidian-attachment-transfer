import os
import shutil

def process_attachments(attachments: list[str], verbose: bool) -> list[str]:
	cleared_attachments = []
	for attachment in attachments:
		if attachment in cleared_attachments:
			continue
		cleared_attachments.append(fix_ref(attachment))
	return cleared_attachments

def fix_ref(attachment: str) -> str:
	if attachment.endswith(".excalidraw"):
		return f"{attachment}.md"
	return attachment


def copy_attachment_if_exists(source_path: str, attachment: str, output_path: str, verbose: bool) -> bool:
	path = os.path.abspath(os.path.join(source_path, attachment))
	exists = os.path.exists(path) and os.path.isfile(path)

	if exists:
		shutil.copy(path, output_path)

	return exists

def copy_across_attachments(source_path: str, attachments: list[str], output_path: str, verbose: bool) -> list[str]:
	not_found = []
	for attachment in attachments:
		success = copy_attachment_if_exists(source_path, attachment, output_path, verbose)
		if not success:
			not_found.append(attachment)
			if verbose:
				print(f"Couldn't find attachment: {attachment}, in source folder: {source_path}")
	return not_found