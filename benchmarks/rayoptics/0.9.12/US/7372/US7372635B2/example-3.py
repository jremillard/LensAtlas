"""Zoom lens, 10 elements, 6.813 to 19.653 mm, f/3.57 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d12, d19, d21
    1: (0.6, 5.56, 7.85, 3.0, 3.21),
    2: (3.5, 2.66, 5.28, 5.69, 3.09),
    3: (5.27, 0.9, 1.1, 9.96, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000126135, 2.52905e-06, -4.00946e-08, -1.87589e-09),
    6: (0.0, -4.93971e-06, 3.84372e-06, -1.00573e-07, -6.58744e-10),
    13: (0.0, -0.000202391, -4.63863e-07, -2.67686e-08, -1.07522e-08),
    14: (0.0, 0.000106475, 2.61409e-06, -3.62177e-07, 0.0),
    20: (0.0, 0.000410682, -2.65177e-05, 1.17779e-06, -3.98281e-08),
    21: (0.0, 0.000352819, -1.96304e-05, 7.23922e-07, -3.11244e-08),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-205.452, 0.8, 1.84666),  # 1
        (10.665, 1.52, None),
        (0.0, 7.4, 1.8061),
        (0.0, 0.2, None),
        (15.074, 2.49, 1.76802),  # 5
        (-14.697, d6, None),
        (153.51, 0.7, 1.883),
        (13.647, 1.15, None),
        (-11.094, 0.7, 1.883),
        (16.398, 1.8, 1.92286),  # 10
        (-32.399, d11, None),
        (0.0, d12, None),
        (9.297, 2.43, 1.58913),
        (-24.419, 0.2, None),
        (9.855, 2.6, 1.497),  # 15
        (-150.333, 0.8, None),
        (19.7, 1.77, 1.60172),
        (-32.398, 0.8, 1.84666),
        (4.457, d19, None),
        (15.828, 2.49, 1.525),  # 20
        (-15.755, d21, None),
        (0.0, 0.88, 1.54771),
        (0.0, 0.89, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 25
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
