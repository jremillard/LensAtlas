"""US9638890B2/example-3: wide-angle lens, 11 elements, 4.089 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 4.089 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.43143, 3.034, (1.51633, 64.14)),  # 1
    (49.66266, 0.1, None),
    (16.43232, 1.039, (1.71299, 53.87)),
    (6.63415, 2.683, None),
    (17.56424, 0.8, (1.71299, 53.87)),  # 5
    (6.12874, 3.103, None),
    (-13.47581, 4.51, (1.48749, 70.24)),
    (-22.84891, 0.1, None),
    (19.48408, 1.086, (1.8, 35.83)),
    (9.99724, 0.791, None),  # 10
    (20.70216, 4.282, (1.90366, 31.31)),
    (-28.6923, 4.777, None),
    (0.0, 2.252, None),  # 13: stop
    (-21.368, 2.317, (1.71299, 53.87)),
    (-10.60228, 0.1, None),  # 15
    (36.49841, 2.626, (1.618, 63.33)),
    (-8.5002, 1.104, (1.88318, 24.65)),
    (-24.86007, 0.1, None),
    (10.25621, 1.675, (1.89959, 38.04)),
    (7.05702, 2.853, (1.497, 81.54)),  # 20
    (-50.72202, 5.0, None),
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 2.695, None),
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
