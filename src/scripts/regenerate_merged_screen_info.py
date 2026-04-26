import sys
from pathlib import Path

project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root / 'src'))

from one_dragon.base.screen.screen_loader import ScreenContext

def regenerate_merged_screen_info():
    """
    重新生成 _od_merged.yml 文件
    使用 ScreenContext 从单独文件加载并合并
    这样可以正确处理 ScreenInfo 的默认值（如 id_mark）
    """
    ctx = ScreenContext()
    ctx.reload(from_separated_files=True)
    ctx.save(screen_id=None, reload_after_save=False)
    print(f"已生成合并文件: {ctx.merge_yml_file_path}")
    print(f"共合并 {len(ctx.screen_info_list)} 个画面配置")

if __name__ == '__main__':
    regenerate_merged_screen_info()
