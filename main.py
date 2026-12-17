import os
import sys

TEXT = "Feature Flag Couped (rollout 100%, kill switch missing)"

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    content = TEXT + '\n'
    
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError('content validation failed')
    
    out_path = f"{out_dir}{os.sep}entry.txt"
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except OSError:
            pass
    
    print(f'{out_path} {len(content)}')

if __name__ == '__main__':
    main()
