1. Bat file double click
2. Open Exe file
3. Bat CMD: cd scenario_runner
4. CMD: cd WindowsNoEditor
5. CMD:  py -3.7 -c "import carla;client=carla.Client('localhost',2000);client.load_world('Town01')" 


변수 적용시:
CMD: cd my_scripts
CMD: py -3.7 filename.py

Pygame window 띄우기:
CMD: cd PythonAPI\examples
CMD: py -3.7 manual_control.py



가장 가까운 vehicle로 이동 command (CMD):
py -3.7 -c "import carla; c=carla.Client('localhost',2000); w=c.get_world(); sp=w.get_spectator(); v=[a for a in w.get_actors() if 'vehicle' in a.type_id][0]; sp.set_transform(v.get_transform())”

돌아가는 exe 목록 보기: tasklist | findstr CarlaUE4
돌아가는 exe 없애기: taskkill /IM CarlaUE4.exe /F
