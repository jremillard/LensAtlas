"""US10274698B2/example-9: camera lens, 22 elements, 50.794 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 50.794 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (363.08525, 2.3, (1.788, 47.37)),  # 1
    (101.66332, 0.12, None),
    (62.02877, 2.887, (1.92286, 18.9)),
    (83.96452, 6.776, None),
    (-135.22234, 2.1, (1.51633, 64.14)),  # 5
    (114.55233, 1.776, None),
    (170.96905, 6.681, (1.43875, 94.66)),
    (-96.47431, 10.347, None),
    (114.86379, 2.2, (1.80518, 25.42)),
    (48.32907, 9.736, (1.43875, 94.66)),  # 10
    (-322.37322, 0.119, None),
    (54.82629, 6.007, (1.7725, 49.6)),
    (221.17636, 7.308, None),
    (-1427.2438, 2.497, (1.43875, 94.66)),
    (-131.79407, 0.999, None),  # 15
    (39.73419, 1.2, (1.497, 81.54)),
    (26.8493, 4.516, None),
    (-196.20856, 1.2, (1.87806, 40.19)),
    (352.89386, 2.218, None),
    (-92.38609, 1.21, (1.59522, 67.73)),  # 20
    (50.29236, 2.353, (1.84666, 23.78)),
    (149.22371, 12.294, None),
    (-34.08533, 1.2, (1.90043, 37.37)),
    (46.13305, 4.585, (1.80518, 25.43)),
    (-70.88486, 25.445, None),  # 25
    (0.0, 1.549, None),  # 26: stop
    (103.40481, 3.961, (1.56883, 56.04)),
    (-89.72209, 0.199, None),
    (35.68995, 8.319, (1.497, 81.54)),
    (-36.8282, 1.5, (1.80518, 25.42)),  # 30
    (193.13725, 7.207, None),
    (51.676, 4.775, (1.84667, 23.79)),
    (-92.84363, 0.12, None),
    (23.86974, 6.597, (1.60311, 60.64)),
    (-101.99595, 2.0, (1.95375, 32.32)),  # 35
    (19.23507, 11.494, None),
    (92.37197, 3.19, (1.62004, 36.26)),
    (-52.37542, 1.22, None),
    (-26.87168, 1.2, (1.788, 47.37)),
    (-101.5155, 5.0, None),  # 40
    (0.0, 2.0, (1.51633, 64.14)),
    (0.0, 27.075, None),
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
