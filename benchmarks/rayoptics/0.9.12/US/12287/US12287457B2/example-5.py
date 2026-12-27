"""US12287457B2/example-5: camera lens, 19 elements, 32.095 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 32.095 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (93.49153, 2.0, (1.48749, 70.24)),  # 1
    (29.70852, 17.353, None),
    (-39.46261, 1.86, (1.58407, 61.77)),
    (-216.50745, 5.05, (1.883, 39.22)),
    (-80.98035, 0.213, None),  # 5
    (553.37274, 4.264, (1.95906, 17.47)),
    (-153.81123, 4.004, None),
    (-60.2182, 1.6, (1.60298, 37.7)),
    (117.8241, 0.843, None),
    (90.81795, 16.92, (1.59522, 67.73)),  # 10
    (-34.79772, 2.0, (1.95375, 32.32)),
    (-55.45369, 0.1, None),
    (457.15507, 3.5, (1.9973, 28.27)),
    (-280.37877, 0.1, None),
    (110.18055, 8.064, (1.59522, 67.73)),  # 15
    (-127.59714, 0.1, None),
    (56.22705, 3.805, (1.59282, 68.62)),
    (87.06432, 1.603, None),
    (33.6174, 8.937, (1.81072, 46.93)),
    (164.66513, 1.01, (1.76014, 26.99)),  # 20
    (31.98498, 2.761, None),
    (63.7156, 1.3, (1.80937, 24.53)),
    (22.7381, 7.0, None),
    (0.0, 7.0, None),  # 24: stop
    (76.80522, 2.5, (1.93536, 34.46)),  # 25
    (-566.47857, 3.012, None),
    (-24.43192, 1.2, (1.90721, 19.64)),
    (-99.86181, 5.486, (1.618, 63.33)),
    (-28.95786, 0.1, None),
    (45.14791, 5.0, (1.96145, 31.85)),  # 30
    (-61.04673, 1.21, (1.58377, 39.62)),
    (24.96457, 3.0, None),
    (66.97436, 4.22, (1.98945, 29.06)),
    (-114.91948, 11.01, None),
    (0.0, 2.15, (1.54763, 54.98)),  # 35
    (0.0, 1.31, None),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.048, None),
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
