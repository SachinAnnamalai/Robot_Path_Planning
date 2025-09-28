import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/autonomous/path_planner/TheElite_Path_Planner/install/path_planner'
