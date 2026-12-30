
#!/bin/bash

cluster=nersc

init_seed=1158
n_of_lat=1
n_of_sub=1

nx=32
ny=32
nz=32
nt=246

# MILC convention in the improved action is: beta=10/g^2
# Here we use plaquette action and so that is not relevant.
# arxiv 1205.0781 convention is beta=6/g^2

# Now one has to calculate spatial and temporal beta. 

# beta_s=beta/xi_0
# beta_t=beta*xi_0

beta_s=2.00000 #in the MILC colde this appears first
beta_t=24.50000 #and this appears second

beta_name="7000"
xi_0_name="3500"

warms=0
trajecs=20
traj_between_meas=1
steps_per_trajectory=4
u0=1.0 # THIS IS !=1 FOR 1-LOOP SYMANZIK
qhb_steps=1

stream="a"

ensemble="32246b7000x3500a"
lat_name="l32246b7000x3500a"
out_name="out32246b7000x3500a"


directory="/global/cfs/projectdirs/m1416/yannis_puregauge/lattices/l32246b7000x3500a"
out_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/outputs/l32246b7000x3500a"
path_build="/global/homes/t/trimisio/my_code/pure_gauge_ani_generation/build"
run_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/runs/rungenl32246b7000x3500a"
submit_dir="/global/cfs/projectdirs/m1416/yannis_puregauge/submits/subgenl32246b7000x3500a"

executable="su3_ora_a_dbl_crayintel_20261230"

sbatch_time="01:00:00"
sbatch_nodes="4"
sbatch_ntasks="492"
sbatch_jobname="wt0"

