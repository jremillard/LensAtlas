"""Zoom lens, 6 elements, 6.421 to 18.471 mm, f/3.3 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.803, 5.397, 1.987),
    2: (4.592, 4.411, 6.555),
    3: (0.55, 5.324, 10.921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00069963, -3.8289e-05, 1.6845e-06, -9.9045e-08),
    6: (0.0, -0.00018911, 2.5782e-05, -2.604e-07, 0.0),
    9: (0.0, 0.0037473, 0.00039515, -5.7133e-05, 1.3231e-05),
    10: (-8.6949, -0.0002346, 7.2885e-05, -1.8393e-05, 1.7472e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-32.124, 1.0, 1.8061),  # 1
        (5.093, 1.276, None),
        (9.074, 1.9, 1.80518),
        (101.12, d4, None),
        (0.0, 0.0, None),  # 5
        (4.169, 2.3, 1.58913),
        (-8.891, 0.7, 1.90366),
        (25.399, 2.4, 1.497),
        (-20.234, d9, None),
        (-20.714, 1.0, 1.6935),  # 10
        (-128.281, d11, None),
        (0.0, 0.86, 1.53996),
        (0.0, 0.27, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.69, None),  # 15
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
