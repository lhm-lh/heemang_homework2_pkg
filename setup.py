from setuptools import setup

package_name = 'heemang_homework2_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='heemang',
    maintainer_email='heemang@example.com',
    description='Heemang Homework 2 Service/Client Example',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'HeemangServer = heemang_homework2_pkg.heemang_server:main',
            'HeemangClient = heemang_homework2_pkg.heemang_client:main',
        ],
    },
)
