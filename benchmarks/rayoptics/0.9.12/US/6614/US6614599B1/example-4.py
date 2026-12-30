"""Zoom lens, 8 elements, 4.374 to 12.648 mm, f/2.31 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14
    1: (16.12, 1.0),
    2: (6.58, 5.73),
    3: (1.0, 13.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000183153, -3.40705e-07, 1.2521e-13, -9.97522e-12),
    8: (0.0, -0.000100639, -1.1843e-06, 2.11991e-07, -9.90194e-09),
    15: (0.0, -0.000401115, 1.35678e-05, -6.19449e-07, 1.00098e-08),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (73.199, 1.1, 1.6968),  # 1
        (13.721, 3.98, None),
        (-1281.699, 0.95, 1.816),
        (8.202, 3.12, None),
        (14.786, 2.05, 1.80518),  # 5
        (88.39, d6, None),
        (0.0, 0.42, None),
        (23.686, 1.66, 1.60311),
        (-16.22, 0.5, None),
        (6.386, 4.62, 1.61272),  # 10
        (-13.321, 0.5, 1.72825),
        (4.469, 2.75, None),
        (46.98, 1.64, 1.51633),
        (-18.186, d14, None),
        (19.128, 2.3, 1.56384),  # 15
        (-14.925, 4.19, None),  # 16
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
