"""US10401593B2/example-10: camera lens, 9 elements, 16.463 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.463 / 1.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.00636, 3.0, (2.00272, 19.32)),  # 1
    (12.49794, 2.8, None),
    (-751.82818, 2.0, (1.5168, 64.2)),
    (12.48453, 5.428, None),
    (25.26094, 4.5, (1.816, 46.62)),  # 5
    (-14.46937, 2.01, (1.51742, 52.43)),
    (-141.14259, 8.0, None),
    (0.0, 1.0, None),  # 8: stop
    (10.99825, 3.5, (1.8042, 46.5)),
    (22.37588, 1.3, None),  # 10
    (-218.9808, 1.0, (1.72825, 28.32)),
    (10.27456, 1.8, None),
    (62.9512, 5.21, (1.59522, 67.73)),
    (-8.1, 1.2, (2.00069, 25.46)),
    (-13.2864, 0.1, None),  # 15
    (26.60961, 3.0, (1.881, 40.14)),
    (281.3361, 5.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 7.853, None),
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
