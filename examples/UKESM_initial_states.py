import os
from copy import deepcopy
import matplotlib.colors as col
import numpy as np
import amrpy_utils as amr

####
# 1.
# Compare the modern ice sheet states
# Differences in thickness, speed and GL position
# For the whole ice sheet and then the ASE
####

####
# 3.
# Difference in thickness, speed and GL position at the end of the two pi spinups
# Compared to each other and to the new modern state
####

####
# 4.
# Plots of cumulative thickness change through the pi forcing and historical forcing periods
# Videos of dH/dt and cumulative dH through these periods
####



# 1.
cs568_thk = amr.BISICLESh5('/mnt/c/Users/tm17544/OneDrive - University of Bristol/Projects/UKESM/UKESM1p2_initial_states/bisicles_cs568c_19510101_plot-AIS.hdf5', 'thickness').flatten()
modern_thk = amr.BISICLESh5('/mnt/c/Users/tm17544/OneDrive - University of Bristol/Projects/UKESM/plot.ant_bm_m3_rb.pladv000832.2d.hdf5', 'thickness').flatten()

cs568_bed = amr.BISICLESh5('/mnt/c/Users/tm17544/OneDrive - University of Bristol/Projects/UKESM/UKESM1p2_initial_states/bisicles_cs568c_19510101_plot-AIS.hdf5', 'Z_base').flatten()
modern_bed = amr.BISICLESh5('/mnt/c/Users/tm17544/OneDrive - University of Bristol/Projects/UKESM/plot.ant_bm_m3_rb.pladv000832.2d.hdf5', 'Z_base').flatten()

cs568_xvel = amr.BISICLESh5('/mnt/c/Users/tm17544/OneDrive - University of Bristol/Projects/UKESM/UKESM1p2_initial_states/bisicles_cs568c_19510101_plot-AIS.hdf5', 'xVel').flatten()
modern_xvel = amr.BISICLESh5('/mnt/c/Users/tm17544/OneDrive - University of Bristol/Projects/UKESM/plot.ant_bm_m3_rb.pladv000832.2d.hdf5', 'xVel').flatten()

cs568_yvel = amr.BISICLESh5('/mnt/c/Users/tm17544/OneDrive - University of Bristol/Projects/UKESM/UKESM1p2_initial_states/bisicles_cs568c_19510101_plot-AIS.hdf5', 'yVel').flatten()
modern_yvel = amr.BISICLESh5('/mnt/c/Users/tm17544/OneDrive - University of Bristol/Projects/UKESM/plot.ant_bm_m3_rb.pladv000832.2d.hdf5', 'yVel').flatten()

cs568_speed = deepcopy(cs568_xvel)
modern_speed = deepcopy(modern_xvel)

cs568_speed.data = np.sqrt(cs568_xvel.data**2 + cs568_yvel.data**2)
modern_speed.data = np.sqrt(modern_xvel.data**2 + modern_yvel.data**2)

## Plot cs568 thickness
fig, ax = amr.plot_map(cs568_thk,
                   kwargs_map={'title':f"Old (cs568) state thickness (m)",
                               'xlabel':'X (m)', 'ylabel':'Y (m)'},
                   kwargs_colorbar={'label':'Thickness (m)'},
                   kwargs_pcolormesh={'cmap':'viridis'})

contour = amr.plot_gls(fig, ax, [cs568_bed, cs568_thk],
                   kwargs_contour={'colors':['white'],
                                      'linewidths':[1.0]})

fig.savefig('cs568_thickness.png', dpi=600)

## Plot modern thickness
fig, ax = amr.plot_map(modern_thk,
                   kwargs_map={'title':f"New modern state thickness (m)",
                               'xlabel':'X (m)', 'ylabel':'Y (m)'},
                   kwargs_colorbar={'label':'Thickness (m)'},
                   kwargs_pcolormesh={'cmap':'viridis'})

contour = amr.plot_gls(fig, ax, [modern_bed, modern_thk],
                   kwargs_contour={'colors':['white'],
                                      'linewidths':[1.0]})

fig.savefig('modern_thickness.png', dpi=600)

## Plot thickness difference
fig, ax = amr.plot_diff_map(cs568_thk, modern_thk,
                   kwargs_map={'title':f"Thickness difference (modern - cs568) (m)",
                               'xlabel':'X (m)', 'ylabel':'Y (m)'},
                   kwargs_colorbar={'label':'Thickness difference (m)'},
                   kwargs_pcolormesh={'cmap':'RdBu',
                                      'norm': col.Normalize(-100, 100)})

contour = amr.plot_gls(fig, ax, [modern_bed, modern_thk],
                   kwargs_contour={'colors':['black'],
                                      'linewidths':[1.0]})

contour = amr.plot_gls(fig, ax, [cs568_bed, cs568_thk],
                   kwargs_contour={'colors':['grey'],
                                      'linewidths':[1.0]})

fig.savefig('modern-old_thickness_difference.png', dpi=600)

## Plot cs568 speed
fig, ax = amr.plot_map(cs568_speed,
                   kwargs_map={'title':f"Old (cs568) state speed (m/a)",
                               'xlabel':'X (m)', 'ylabel':'Y (m)'},
                   kwargs_colorbar={'label':'Speed (m/a)'},
                   kwargs_pcolormesh={'cmap':'Blues',
                                      'norm': col.LogNorm(vmin=1e-1, vmax=2e3)})

contour = amr.plot_gls(fig, ax, [cs568_bed, cs568_thk],
                   kwargs_contour={'colors':['black'],
                                      'linewidths':[1.0]})

fig.savefig('cs568_speed.png', dpi=600)

## Plot modern speed
fig, ax = amr.plot_map(modern_speed,
                   kwargs_map={'title':f"New modern state speed (m/a)",
                               'xlabel':'X (m)', 'ylabel':'Y (m)'},
                   kwargs_colorbar={'label':'Speed (m/a)'},
                   kwargs_pcolormesh={'cmap':'Blues',
                                      'norm': col.LogNorm(vmin=1e-1, vmax=2e3)})

contour = amr.plot_gls(fig, ax, [modern_bed, modern_thk],
                   kwargs_contour={'colors':['black'],
                                      'linewidths':[1.0]})

fig.savefig('modern_speed.png', dpi=600)

## Plot speed difference
fig, ax = amr.plot_diff_map(cs568_speed, modern_speed,
                   kwargs_map={'title':f"Speed difference (modern - cs568) (m/a)",
                               'xlabel':'X (m)', 'ylabel':'Y (m)'},
                   kwargs_colorbar={'label':'Speed difference (m/a)'},
                   kwargs_pcolormesh={'cmap':'RdBu',
                                      'norm': col.Normalize(-100, 100)})

contour = amr.plot_gls(fig, ax, [modern_bed, modern_thk],
                   kwargs_contour={'colors':['black'],
                                      'linewidths':[1.0]})

contour = amr.plot_gls(fig, ax, [cs568_bed, cs568_thk],
                   kwargs_contour={'colors':['grey'],
                                      'linewidths':[1.0]})

fig.savefig('modern-old_speed_difference.png', dpi=600)