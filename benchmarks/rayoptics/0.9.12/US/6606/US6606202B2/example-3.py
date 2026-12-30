"""Zoom lens, 12 elements, 4.32 to 41.99 mm, f/1.65 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d24
    1: (0.95, 20.15, 3.38, 3.34, 1.791802),
    2: (3.69, 17.4, 2.86, 3.87, 1.789036),
    3: (14.69, 6.4, 1.1, 5.63, 1.78933),
    4: (19.27, 1.82, 4.03, 2.7, 1.797498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.4116, 2.7609e-05, -8.5019e-07, 3.619e-08, -4.3523e-10),
    20: (1.868, -0.00012375, -2.0008e-06, 9.8823e-08, -3.1643e-09),
}  # fmt: skip


def rows(d5, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (45.339, 1.4, 1.84666),  # 1
        (25.277, 7.15, 1.48749),
        (-143.743, 0.2, None),
        (21.093, 3.63, 1.7725),
        (55.734, d5, None),  # 5
        (116.971, 0.6, 1.84666),
        (5.139, 2.49, None),
        (-18.998, 0.5, 1.83481),
        (35.255, 0.46, None),
        (10.708, 2.74, 1.84666),  # 10
        (-13.62, 0.5, 1.48749),
        (13.402, d12, None),
        (0.0, 3.3, None),
        (12.95, 2.02, 1.7433),
        (1012.66, 4.45, None),  # 15
        (18.159, 0.5, 1.84666),
        (7.41, 2.59, 1.48749),
        (-123.906, 1.19, None),
        (0.0, d19, None),
        (12.94, 2.5, 1.7433),  # 20
        (-16.087, 0.5, 1.84666),
        (-250.473, d22, None),
        (0.0, 3.6, 1.51633),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
