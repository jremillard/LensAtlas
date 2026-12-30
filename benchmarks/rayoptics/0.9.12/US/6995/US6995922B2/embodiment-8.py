"""Zoom lens, 9 elements, 4.6039 to 13.1994 mm, f/2.8634 to 4.5306. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (0.99877, 6.47386, 5.54148, 1.37738, 1.19791, 0.8997),
    2: (3.91855, 3.54652, 3.31646, 3.62339, 1.19758, 0.87855),
    3: (6.5728, 0.89974, 0.99874, 5.91816, 1.19992, 0.89957),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00095837, -1.1998e-05, 1.1926e-07),
    3: (0.0, -0.00052184, 1.4369e-06, 1.3193e-08),
    5: (0.0, -0.00085131, 0.00012914, -5.4974e-06),
    6: (0.0, -0.0018812, 0.00017977, -1.1418e-05),
    10: (0.0, -0.00090524, -1.4899e-05, -2.7354e-06),
    11: (0.0, 0.00020252, -1.5683e-05, -2.5889e-07),
    17: (0.0, 0.00013132, 2.2399e-05, -2.5971e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-9.452, 8.2, 1.80518),  # 1
        (0.0, 0.15, None),
        (9.6078, 2.3, 1.788),
        (-36.5601, d4, None),
        (-12.2968, 0.8, 1.7432),  # 5
        (5.0653, 0.6, None),
        (7.3064, 1.5, 1.84666),
        (30.2966, d8, None),
        (0.0, d9, None),
        (10.4103, 5.8865, 1.6935),  # 10
        (-6.939, 0.15, None),
        (8.4519, 2.4987, 1.51742),
        (-10.7434, 0.7, 1.84666),
        (4.15, d14, None),
        (6.0955, 1.8, 1.48749),  # 15
        (9.7078, d16, None),
        (8.7554, 1.8, 1.58423),
        (0.0, 0.7, None),
        (0.0, 0.6, 1.51633),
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
