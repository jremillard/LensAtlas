"""US10274698B2/example-5: camera lens, 20 elements, 51.754 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 51.754 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (101.58186, 2.3, (1.48749, 70.24)),  # 1
    (46.93448, 1.345, None),
    (46.6581, 3.841, (1.80809, 22.76)),
    (63.76593, 8.588, None),
    (-178.82703, 2.3, (1.91082, 35.25)),  # 5
    (262.87038, 1.206, None),
    (194.77054, 7.181, (1.43875, 94.66)),
    (-101.68079, 12.585, None),
    (78.64071, 2.2, (1.80518, 25.42)),
    (46.58638, 10.307, (1.43875, 94.66)),  # 10
    (-463.38032, 0.119, None),
    (52.71886, 5.964, (1.74808, 52.94)),
    (152.88037, 8.251, None),
    (290.54416, 2.665, (1.43875, 94.66)),
    (-262.55976, 1.001, None),  # 15
    (84.83984, 1.2, (1.59522, 67.73)),
    (22.01212, 5.838, None),
    (-60.55231, 1.2, (1.741, 52.64)),
    (62.66885, 0.59, None),
    (43.70235, 3.744, (1.80518, 25.42)),  # 20
    (-293.40033, 8.894, None),
    (-27.18456, 1.2, (1.497, 81.54)),
    (-211.67295, 24.676, None),
    (0.0, 1.55, None),  # 24: stop
    (112.95222, 3.599, (1.71855, 55.3)),  # 25
    (-95.58218, 0.199, None),
    (37.10173, 7.907, (1.497, 81.54)),
    (-36.93928, 1.3, (1.93407, 24.09)),
    (520.96761, 7.003, None),
    (60.11914, 4.675, (1.84667, 23.79)),  # 30
    (-79.27606, 0.12, None),
    (27.14052, 6.387, (1.59282, 68.62)),
    (-95.02558, 1.4, (1.90627, 37.37)),
    (21.58292, 11.494, None),
    (85.66741, 3.698, (1.54993, 45.64)),  # 35
    (-52.45877, 3.219, None),
    (-25.55472, 1.2, (1.82646, 45.35)),
    (-58.29488, 5.0, None),
    (0.0, 2.0, (1.51633, 64.14)),
    (0.0, 26.603, None),  # 40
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
