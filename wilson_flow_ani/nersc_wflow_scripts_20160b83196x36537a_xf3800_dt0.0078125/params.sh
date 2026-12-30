
#!/bin/bash

cluster=nersc

first_lattice=101
traj_step=1

n_of_lat=600
n_of_sub=1

nx=20
ny=20
nz=20
nt=160

lat_name="l20160b83196x36537a"
out_name="wflow20160b83196x36537a_xf3800_dt0.0078125"

xi_f=3.8

flow_action="wilson"
exp_order="16"
dt="0.0078125"
stoptime="14.0"


directory="/global/cfs/projectdirs/m1416/yannis_puregauge/lattices/l20160b83196x36537a"
out_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/outputs/l20160b83196x36537a"
path_build="/global/homes/t/trimisio/my_code/wilson_flow_ani/build"
run_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/runs/runwflowl20160b83196x36537a_xf3800_dt0.0078125"
submit_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/submits/subwflowl20160b83196x36537a_xf3800_dt0.0078125"

executable="region_flow_bbb_a_dbl_crayintel_20251110"

sbatch_time="20:00:00"
sbatch_nodes="2"
sbatch_ntasks="256"
sbatch_jobname="fs2"

