import os

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
output_path = os.path.join(output_dir, 'entry.txt')

with open(output_path, 'w') as f:
    f.write("The spin cycle isn't dancing, it's judging your life choices\n")
