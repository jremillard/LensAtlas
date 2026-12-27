"""US10274709B2/example-5: camera lens, 13 elements, 118.992 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 118.992 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.82662, 5.027, (1.48749, 70.24)),  # 1
    (-1077.13764, 0.15, None),
    (42.44558, 6.639, (1.497, 81.54)),
    (-3289.30984, 1.5, (1.62588, 35.7)),
    (33.46589, 1.278, None),  # 5
    (45.83183, 4.074, (1.804, 46.58)),
    (230.75096, 2.5, None),
    (-364.60488, 1.5, (1.72916, 54.68)),
    (38.05748, 2.888, None),
    (-1344.0248, 1.51, (1.51742, 52.43)),  # 10
    (29.39772, 3.906, (1.80518, 25.42)),
    (72.94994, 23.134, None),
    (0.0, 2.0, None),  # 13: stop
    (101.4981, 6.01, (1.59522, 67.73)),
    (-36.29705, 1.5, (1.8044, 39.59)),  # 15
    (-79.31653, 26.445, None),
    (-222081.53762, 5.875, (1.497, 81.54)),
    (-31.43658, 1.5, (1.72342, 37.95)),
    (-47.71266, 39.863, None),
    (-52.47865, 1.51, (1.618, 63.33)),  # 20
    (93.1142, 4.031, (1.801, 34.97)),
    (-854.66935, 28.954, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.076, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
