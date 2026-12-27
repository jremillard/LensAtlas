"""US9389400B2/example-1: camera lens, 23 elements, 51.517 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 51.517 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (274.96102, 2.39, (1.801, 34.97)),  # 1
    (77.90148, 7.85, (1.497, 81.54)),
    (-1203.4729, 0.2, None),
    (97.12166, 5.0, (1.43875, 94.94)),
    (3892.40898, 0.2, None),  # 5
    (62.76476, 6.0, (1.497, 81.54)),
    (583.05158, 1.647, None),
    (110.71627, 5.71, (1.72047, 34.71)),
    (-42.66766, 1.55, (1.6223, 53.17)),
    (24.37958, 4.958, None),  # 10
    (-78.43069, 1.26, (1.497, 81.54)),
    (25.54612, 5.501, (1.84661, 23.88)),
    (105.31259, 4.001, None),
    (-28.87373, 1.25, (1.91082, 35.25)),
    (391.32559, 11.849, None),  # 15
    (-349.16836, 2.95, (1.801, 34.97)),
    (-38.22034, 0.1, None),
    (63.65733, 4.31, (1.618, 63.33)),
    (-39.25049, 1.15, (1.80518, 25.42)),
    (0.0, 32.001, None),  # 20
    (0.0, 1.3, None),  # 21: stop
    (27.59915, 6.985, (1.497, 81.54)),
    (-58.46986, 0.15, None),
    (34.60348, 2.55, (1.65412, 39.68)),
    (95.9699, 1.61, None),  # 25
    (-53.62431, 1.21, (1.90366, 31.31)),
    (22.84961, 6.512, (1.497, 81.54)),
    (-84.57206, 2.5, None),
    (293.69564, 3.771, (1.80518, 25.42)),
    (-23.04083, 0.95, (1.58913, 61.13)),  # 30
    (33.63593, 2.693, None),
    (-43.53615, 1.05, (1.801, 34.97)),
    (62.25169, 3.752, None),
    (51.53927, 6.921, (1.8, 29.84)),
    (-39.86271, 3.848, None),  # 35
    (50.27571, 7.368, (1.48749, 70.24)),
    (-26.02866, 1.31, (1.80518, 25.42)),
    (-69.728, 3.069, None),
    (-30.18711, 1.31, (1.91082, 35.25)),
    (-51.30966, 26.063, None),  # 40
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 1.997477, None),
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
