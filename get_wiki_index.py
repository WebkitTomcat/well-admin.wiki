# -*- coding: utf-8 -*-
# @Author: hectorqiu
# @Date:   2019-01-09 18:23:48
# @Last Modified by:   hectorqiu
# @Last Modified time: 2019-06-03 18:11:51
"""
# 用法

python3 get_wiki_index.py

或直接更新 home.md

python3 get_wiki_index.py > home.md
"""


import sys

import os
import argparse

PYTHON_VERSION = sys.version_info[0]

if PYTHON_VERSION != 3:
    print('需要在 python 3 环境下运行哦！')


def get_wiki_file_paths(root_path, prefix=''):

    vo_list = []

    for filename in sorted(os.listdir(root_path)):

        file_path = os.path.join(root_path, filename)

        if os.path.isfile(file_path):
            if get_ext(file_path) == '.md':
                related_path = os.path.join(prefix, filename)[:-3]
                name = related_path
                vo_list.append((name, related_path))
        else:
            # dir
            dir_path = file_path
            if not filename.startswith('.'):
                sub_vo_list = get_wiki_file_paths(dir_path, prefix=filename)
                vo_list.extend(sub_vo_list)

    return vo_list


def get_ext(filename):
    """获取文件名后缀（小写），如: .jpg"""
    return os.path.splitext(filename)[1].lower()


def _print(obj):
    if (PYTHON_VERSION == 3):
        print(obj)
    else:
        print(obj)


if __name__ == '__main__':

    parser = argparse.ArgumentParser("根据 wiki 文件的目录结构，生成导航")
    parser.add_argument(
        "--path",
        help="wiki 文件的根目录",
        type=str,
        required=False,
        default='.'
    )
    args = parser.parse_args()

    _print("## API 文档")

    _print("本目录通过 `python3 get_wiki_index.py > home.md` 生成")

    vo_list = get_wiki_file_paths(args.path)

    last_main_dir = ''
    for vo in vo_list:
        arr = vo[0].split('/')

        main_dir = ''
        filename = vo[0]
        if filename == 'home':
            continue

        if len(arr) == 2:
            main_dir = arr[0]
            filename = arr[-1]

        if last_main_dir != main_dir:
            dir_str = "##### %s\n" % main_dir.replace('-', '. ', 1)
            print(dir_str)

            last_main_dir = main_dir

        """
        if '.' in filename:
            filename = filename.split(".", 1)[-1]
        """

        if '-' in filename:
            filename = filename.replace('-', ' ')

        _print(' - [%s](/%s)' % (filename, vo[1]))


