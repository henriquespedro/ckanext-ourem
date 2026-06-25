from setuptools import setup, find_packages

setup(
    name='ckanext-ourem',
    version='1.0.0',
    description='Tema do portal de Dados Abertos do Município de Ourém',
    author='Município de Ourém — Divisão de SIG',
    author_email='sig@cm-ourem.pt',
    url='https://dados.cm-ourem.pt',
    packages=find_packages(exclude=['ez_setup', 'examples', 'tests']),
    include_package_data=True,
    zip_safe=False,
    entry_points={
        'ckan.plugins': [
            'ourem_theme = ckanext.ourem.plugin:OuremThemePlugin',
        ],
    },
)
