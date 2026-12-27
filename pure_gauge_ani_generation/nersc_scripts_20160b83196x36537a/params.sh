
#!/bin/bash

cluster=nersc

init_seed=1158
n_of_lat=5000
n_of_sub=5

nx=20
ny=20
nz=20
nt=160

# MILC convention in the improved action is: beta=10/g^2
# Here we use plaquette action and so that is not relevant.
# arxiv 1205.0781 convention is beta=6/g^2

# Now one has to calculate spatial and temporal beta. 

# beta_s=beta/xi_0
# beta_t=beta*xi_0

beta_s=2.27703 #in the MILC colde this appears first
beta_t=30.39732 #and this appears second

beta_name="83196"
xi_0_name="36537"

warms=0
trajecs=20
traj_between_meas=1
steps_per_trajectory=4
u0=1.0 # THIS IS !=1 FOR 1-LOOP SYMANZIK
qhb_steps=1

stream="a"

ensemble="20160b83196x36537a"
lat_name="l20160b83196x36537a"
out_name="out20160b83196x36537a"


directory="/global/cfs/projectdirs/m1416/yannis_puregauge/lattices/l20160b83196x36537a"
out_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/outputs/l20160b83196x36537a"
path_build="/global/homes/t/trimisio/my_code/pure_gauge_ani_generation/build"
run_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/runs/rungenl20160b83196x36537a"
submit_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/submits/subgenl20160b83196x36537a"

executable="su3_ora_symzk0_a_dbl_crayintel_20250404"

sbatch_time="20:00:00"
sbatch_nodes="4"
sbatch_ntasks="400"
sbatch_jobname="x4e0"

