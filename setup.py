# -*- coding: utf-8 -*-
from setuptools import setup

setup(
    name='babel',
    version='2.19.0',
    description='Internationalization utilities',
    author_email='Armin Ronacher <armin.ronacher@active-4.com>',
    maintainer_email='Aarni Koskela <akx@iki.fi>',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Environment :: Web Environment',
        'Intended Audience :: Developers',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3 :: Only',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Programming Language :: Python :: 3.15',
        'Programming Language :: Python :: Implementation :: CPython',
        'Programming Language :: Python :: Implementation :: PyPy',
        'Topic :: Software Development :: Internationalization',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    extras_require={
        'dev': [
            'freezegun~=1.0',
            'jinja2>=3.0',
            'pytest-cov',
            'pytest>=6.0',
            'pytz',
            'setuptools',
            'tzdata; sys_platform == "win32"',
        ],
    },
    entry_points={
        'console_scripts': [
            'pybabel = babel.messages.frontend:main',
        ],
        'babel.checkers': [
            'num_plurals = babel.messages.checkers:num_plurals',
            'python_format = babel.messages.checkers:python_format',
        ],
        'babel.extractors': [
            'ignore = babel.messages.extract:extract_nothing',
            'javascript = babel.messages.extract:extract_javascript',
            'python = babel.messages.extract:extract_python',
        ],
        'distutils.commands': [
            'compile_catalog = babel.messages.setuptools_frontend:compile_catalog',
            'extract_messages = babel.messages.setuptools_frontend:extract_messages',
            'init_catalog = babel.messages.setuptools_frontend:init_catalog',
            'update_catalog = babel.messages.setuptools_frontend:update_catalog',
        ],
        'distutils.setup_keywords': [
            'message_extractors = babel.messages.setuptools_frontend:check_message_extractors',
        ],
    },
    packages=[
        'babel',
        'babel.localtime',
        'babel.messages',
    ],
    package_data={
        "babel": [
            "py.typed"
        ]
    },
    include_package_data=True,
)
