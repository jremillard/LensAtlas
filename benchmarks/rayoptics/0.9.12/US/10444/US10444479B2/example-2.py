"""US10444479B2/example-2: camera lens, 23 elements, 16.255 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 16.255 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (75.95708, 2.319, (1.91082, 35.25)),  # 1
    (33.55713, 12.8, None),
    (-486.89275, 2.201, (1.90088, 36.35)),
    (59.29143, 17.337, None),
    (60.19182, 4.001, (1.89286, 20.36)),  # 5
    (84.04152, 7.174, None),
    (2669.1811, 5.501, (1.50116, 80.85)),
    (-117.64746, 4.456, None),
    (260.41398, 2.199, (1.66972, 32.28)),
    (41.88532, 13.12, (1.48271, 85.8)),  # 10
    (-83.33327, 0.12, None),
    (88.76264, 4.338, (1.70656, 56.96)),
    (-422.69332, 1.007, None),
    (89.71789, 3.628, (1.57297, 71.3)),
    (-167.16375, 1.009, None),  # 15
    (57.26885, 1.2, (1.90968, 36.99)),
    (27.32247, 6.291, None),
    (-44.4446, 1.201, (1.43875, 94.66)),
    (32.89684, 3.418, None),
    (36.39245, 5.61, (1.5927, 35.31)),  # 20
    (-35.99958, 1.057, (1.59282, 68.62)),
    (480.49877, 19.711, None),
    (-27.76711, 1.054, (1.59282, 68.62)),
    (-178.93785, 2.114, (1.5927, 35.31)),
    (-122.06869, 20.31, None),  # 25
    (0.0, 1.405, None),  # 26: stop
    (133.74757, 3.001, (1.84667, 23.83)),
    (-89.86159, 0.428, None),
    (34.0552, 7.712, (1.497, 81.54)),
    (-31.5754, 1.101, (1.95283, 32.41)),  # 30
    (863.74902, 9.513, None),
    (107.44231, 4.201, (1.74964, 35.28)),
    (-50.99343, 1.095, None),
    (43.40691, 1.363, (1.95199, 32.51)),
    (18.24527, 5.52, (1.72065, 56.21)),  # 35
    (119.45431, 2.301, None),
    (36.10682, 10.929, (1.43875, 94.66)),
    (-23.70138, 1.006, (2.001, 29.13)),
    (24.93874, 8.891, None),
    (35.37002, 5.603, (1.48212, 64.51)),  # 40
    (-50.49723, 0.0, None),
    (0.0, 2.3, (1.51633, 64.14)),
    (0.0, 20.265, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
