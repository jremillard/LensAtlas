"""US10634874B2/example-1: zoom lens, 24 elements, 8.09 to 186.99 mm, f/1.86 to 2.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d12, d21, d24, d32
    1: (8.09, 1.86, 1.04, 50.98, 10.0, 35.65),
    2: (59.72, 1.86, 44.12, 2.65, 14.19, 36.72),
    3: (186.99, 2.96, 52.51, 2.76, 1.29, 41.11),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (0.0, 1.005294e-07, 5.2398512e-11, -1.7512379e-13, 3.7976355e-16, -4.8613057e-19, 3.8205957e-22, -1.8037912e-25, 4.6844462e-29, -5.136947e-33),
    13: (0.0, 4.8215119e-06, -2.3658343e-08, 6.0301433e-10, -1.7465769e-11, 3.4211689e-13, -3.8654089e-15, 2.4363541e-17, -7.9838847e-20, 1.0592695e-22),
}  # fmt: skip


def rows(d12, d21, d24, d32):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-156.5642, 2.0, (1.8061, 33.27)),  # 1
        (221.8878, 1.481, None),
        (237.5318, 11.07, (1.43387, 95.18)),
        (-168.4311, 0.12, None),
        (373.9522, 6.92, (1.437, 95.1)),  # 5
        (-275.4858, 7.25, None),
        (148.6414, 8.14, (1.43387, 95.18)),
        (-485.0637, 0.12, None),
        (123.3806, 9.87, (1.437, 95.1)),
        (-263.3672, 0.6, None),  # 10
        (58.457, 4.79, (1.76385, 48.49)),
        (93.6571, d12, None),
        (79.8915, 0.9, (2.001, 29.13)),
        (14.3878, 5.7329, None),
        (-47.2697, 0.71, (1.8485, 43.79)),  # 15
        (105.297, 6.29, (1.85896, 22.73)),
        (-14.214, 0.74, (1.95375, 32.32)),
        (317.8607, 0.4872, None),
        (38.0295, 3.14, (1.80518, 25.46)),
        (-160.723, 0.74, (1.8042, 46.5)),  # 20
        (196.7237, d21, None),
        (-28.738, 0.75, (1.834, 37.34)),
        (60.174, 2.05, (1.98613, 16.48)),
        (-450.7975, d24, None),
        (0.0, 1.9801, None),  # 25: stop
        (-361.5323, 3.43, (1.56883, 56.04)),
        (-39.9807, 0.12, None),
        (224.9682, 2.59, (1.72342, 37.95)),
        (-108.9684, 2.542, None),
        (60.6005, 5.75, (1.51633, 64.14)),  # 30
        (-46.082, 0.92, (1.95375, 32.32)),
        (-820.4566, d32, None),
        (844.6006, 3.08, (1.738, 32.33)),
        (-59.1866, 4.3224, None),
        (41.481, 5.44, (1.48749, 70.24)),  # 35
        (-49.507, 0.86, (1.95375, 32.32)),
        (33.8525, 1.3423, None),
        (40.1704, 7.5, (1.53775, 74.7)),
        (-26.659, 0.88, (1.8707, 40.73)),
        (-80.5818, 1.2443, None),  # 40
        (76.6845, 6.2386, (1.58144, 40.75)),
        (-43.9672, 0.2, None),
        (0.0, 1.0, (1.5278, 58.67)),
        (0.0, 5.0654, None),
        (0.0, 33.0, (1.60859, 46.44)),  # 45
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.5015, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
