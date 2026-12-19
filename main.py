import argparse
import os

from file_operation_functions import get_output_path, get_source_path
from extract_functions import get_all_attachment_embeds
from attachment_functions import process_attachments, copy_across_attachments


def main():
	print("Hello from obsidian-attachment-transfer!")

	parser = argparse.ArgumentParser(description="Obsidian attachment transfer")
	parser.add_argument('note_source', action='store', metavar='path-to-folder-of-md-notes', help='Set the note source location')
	parser.add_argument('attachment_sources', action='store', metavar='path-to-attachment-folders', help='Set the attachment source locations', nargs='*')
	parser.add_argument('--output', action='store', metavar='path-to-output-location', help='Set where the attachments are copied to')
	parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
	args = parser.parse_args()

	try:
		output_path = get_output_path(args.output)
		
		attachment_list = get_all_attachment_embeds(args.note_source, args.verbose)
		if args.verbose:
			for attachment in attachment_list:
				print(f'Attachment: {attachment}')

		attachment_list = process_attachments(attachment_list, args.verbose)

		for source in args.attachment_sources:
			source_path = get_source_path(source)
			attachment_list = copy_across_attachments(source_path, attachment_list, output_path, args.verbose)

	except Exception as e:
		print(f'Error transfering attachments: {e}')


if __name__ == "__main__":
	main()