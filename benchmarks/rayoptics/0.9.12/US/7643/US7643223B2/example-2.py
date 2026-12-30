"""Folded zoom lens for flat cameras, 5.09 to 17.74 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d21
    1: (0.6, 7.37, 9.01, 2.76, 2.63),
    2: (4.17, 3.82, 5.16, 6.53, 2.7),
    3: (7.49, 0.5, 1.05, 9.85, 3.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.74286e-05, -4.90551e-06, 2.16049e-07, -3.54125e-09),
    6: (0.0, 7.74875e-05, -4.01517e-06, 1.87904e-07, -3.17544e-09),
    7: (0.0, 0.00086983, -5.43495e-05, 1.24045e-06, -1.96967e-08),
    8: (0.0, 0.000908, -4.45144e-05, -2.03614e-08, 0.0),
    12: (0.0, 0.000802256, 3.87597e-05, 8.67712e-07, 0.0),
    13: (0.0, 0.000909983, 4.81706e-05, 1.20183e-06, 0.0),
    15: (0.0, -3.82018e-06, 3.54013e-05, -2.64602e-06, 1.47956e-07),
    16: (0.0, 0.000212556, 3.84434e-05, -3.21279e-06, 2.00561e-07),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (94.62, 0.8, 2.00069),  # 1
        (10.091, 2.42, None),
        (0.0, 8.2, 1.90366),
        (0.0, 0.2, None),
        (17.799, 2.8, 1.76802),  # 5
        (-14.462, d6, None),
        (-38.54, 0.69, 1.83481),
        (22.125, 1.02, None),
        (-12.291, 1.81, 1.92286),
        (-6.346, 0.7, 1.883),  # 10
        (388.644, d11, None),
        (12.627, 1.07, 1.6779),
        (107.441, 0.59, None),
        (0.0, d14, None),
        (8.255, 2.31, 1.497),  # 15
        (-26.827, 0.15, None),
        (6.965, 3.36, 1.755),
        (-15.86, 0.61, 2.0033),
        (4.442, d19, None),
        (10.799, 2.53, 1.48749),  # 20
        (-32.352, d21, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 25
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
