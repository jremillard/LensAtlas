"""US10274698B2/example-10: camera lens, 20 elements, 51.717 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 51.717 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (84.33302, 2.3, (1.497, 81.54)),  # 1
    (46.47702, 1.245, None),
    (45.5022, 2.939, (1.92286, 20.88)),
    (56.56331, 9.512, None),
    (-169.7109, 2.3, (1.90265, 35.72)),  # 5
    (267.6183, 1.09, None),
    (176.97175, 7.055, (1.43875, 94.66)),
    (-108.07583, 12.813, None),
    (81.86593, 2.2, (1.80518, 25.42)),
    (46.46573, 10.018, (1.43875, 94.66)),  # 10
    (-495.059, 0.119, None),
    (54.03392, 5.821, (1.74808, 52.94)),
    (182.13623, 8.565, None),
    (219.25407, 2.67, (1.43875, 94.66)),
    (-269.90546, 1.0, None),  # 15
    (86.81531, 1.2, (1.59536, 65.33)),
    (22.16664, 5.913, None),
    (-58.24121, 1.2, (1.74431, 53.57)),
    (63.12221, 0.708, None),
    (44.76345, 3.702, (1.80518, 25.42)),  # 20
    (-245.08708, 8.92, None),
    (-27.41677, 1.2, (1.497, 81.54)),
    (-228.52236, 24.682, None),
    (0.0, 1.549, None),  # 24: stop
    (113.98776, 3.527, (1.71855, 55.3)),  # 25
    (-92.98804, 0.199, None),
    (36.95164, 7.753, (1.497, 81.54)),
    (-36.99799, 1.3, (1.93407, 24.09)),
    (500.91063, 7.477, None),
    (59.75851, 4.61, (1.84667, 23.79)),  # 30
    (-79.40423, 0.12, None),
    (27.4918, 6.385, (1.59282, 68.62)),
    (-90.28915, 1.4, (1.90627, 37.37)),
    (21.75573, 11.494, None),
    (85.84535, 3.702, (1.54993, 45.64)),  # 35
    (-50.12489, 3.179, None),
    (-25.65613, 1.2, (1.82646, 45.35)),
    (-61.80456, 5.0, None),
    (0.0, 2.0, (1.51633, 64.14)),
    (0.0, 26.455, None),  # 40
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
