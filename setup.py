from setuptools import setup, find_packages

setup(
    name='data-lifecycle-manager',
    version='0.1.0',
    description='Automated cloud-native data lifecycle management.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/data-lifecycle-manager',
    packages=find_packages(),
    python_requires='>=3.11',
    install_requires=[
        'boto3>=1.18.0',  # For AWS Lambda and AWS Glue
        'apache-iceberg>=0.12.0',  # For Apache Iceberg integration
        'pydantic>=2.0.0',  # For data validation and settings management
        'dagster>=0.14.0',  # For orchestrating data workflows
    ],
    classifiers=[
        'Programming Language :: Python :: 3.11',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    entry_points={
        'console_scripts': [
            'data-lifecycle-manager=data_lifecycle_manager.cli:main',
        ],
    },
    include_package_data=True,
    zip_safe=False,
)