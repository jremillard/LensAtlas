"""Zoom lens, 6 elements, 36 to 102 mm, f/4.6 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (0.95, 21.587, 47.63895),
    2: (12.246, 11.033, 58.19131),
    3: (23.835, 1.5, 67.7222),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 6.9005e-06, 4.0223e-09, -8.3837e-11, 0.0, 0.0),
    3: (0.0, -1.5797e-06, -7.6416e-10, -5.7177e-11, 0.0, 0.0),
    4: (0.0, -2.2329e-06, 1.7361e-08, -5.5543e-12, 0.0, 0.0),
    5: (0.0, 1.6382e-05, -3.1417e-07, 2.1757e-09, -1.01e-11, 2.52e-14),
    7: (0.0, -5.7908e-05, 3.8554e-07, 1.0642e-09, -2.34e-11, 4.95e-14),
    8: (0.0, -7.3171e-05, 2.7232e-07, -1.2718e-09, -6.0352e-13, -2.1775e-14),
    10: (0.0, -1.5354e-05, 2.8167e-08, -1.681e-09, 1.2133e-11, -3.6572e-14),
    12: (0.0, 2.3886e-05, 6.4483e-08, -1.3893e-10, 0.0, 0.0),
    13: (0.0, 7.8663e-05, 2.0154e-07, 1.7815e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (2186.987, 1.528, 1.7856),  # 1
        (31.123, 0.966, None),
        (24.393, 6.183, 1.6425),
        (-59.821, d4, None),
        (-91.063, 1.5, 1.7725),  # 5
        (14.604, 4.7, None),
        (40.291, 2.603, 1.70055),
        (639.492, d8, None),
        (0.0, 2.0, None),
        (16.912, 5.233, 1.618),  # 10
        (-58.011, 5.717, None),
        (-52.884, 6.087, 1.84666),
        (105.345, d13, None),  # 13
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
