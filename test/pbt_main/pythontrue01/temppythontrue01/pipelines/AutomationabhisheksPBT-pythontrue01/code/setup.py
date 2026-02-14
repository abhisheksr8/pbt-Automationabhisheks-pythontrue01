from setuptools import setup, find_packages
setup(
    name = 'AutomationabhisheksPBT-pythontrue01',
    version = '1.0',
    packages = (
      find_packages(include = ('automationabhishekspbtpythontrue01*', ))
      + ['prophecy_config_instances.automationabhishekspbtpythontrue01']
    ),
    package_dir = {
      'prophecy_config_instances.automationabhishekspbtpythontrue01': 'configs/resources/automationabhishekspbtpythontrue01'
    },
    package_data = {'prophecy_config_instances.automationabhishekspbtpythontrue01' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.10'],
    entry_points = {
'console_scripts' : [
'main = automationabhishekspbtpythontrue01.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
