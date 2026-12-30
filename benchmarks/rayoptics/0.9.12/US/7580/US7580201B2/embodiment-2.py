"""Zoom lens, 10 elements, 8.09 to 31.28 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d20
    1: (0.965, 16.0326, 4.6212, 3.3118, 4.336711),
    2: (10.507, 6.69, 1.14, 6.7124, 5.283799),
    3: (19.652, 0.8, 1.0, 14.408, 3.738216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.6868e-05, -1.3882e-07, 4.2351e-10, 0.0),
    11: (0.0, -0.000157, 9.7583e-07, -4.1163e-08, 6.3989e-10),
    17: (0.0, -6.3985e-05, 6.2073e-07, -1.1467e-08, 4.3291e-11),
}  # fmt: skip


def rows(d4, d9, d10, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (30.785, 5.99, 1.4875),  # 1
        (-112.994, 0.482, None),
        (-73.675, 1.1, 1.8466),
        (-102.5261, d4, None),
        (250.1909, 2.3, 1.5855),  # 5
        (8.1606, 6.012, None),
        (-18.5408, 2.4, 1.4875),
        (15.87, 4.747, 1.8052),
        (-188.8243, d9, None),
        (0.0, d10, None),  # 10
        (12.2297, 0.08, 1.52),
        (11.5217, 5.3, 1.5688),
        (-21.0762, 0.1, None),
        (13.117, 4.171, 1.7432),
        (-52.5876, 1.279, 1.8466),  # 15
        (6.9, d16, None),
        (10.4217, 4.8, 1.5247),
        (361.2205, 0.0, None),
        (0.0, 2.0, 1.51633),
        (0.0, d20, None),  # 20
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
