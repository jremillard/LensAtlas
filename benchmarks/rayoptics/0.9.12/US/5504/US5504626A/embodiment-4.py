"""Zoom lens, 11 elements, 29 to 106.1 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13, d17, d21
    1: (23.2397, 24.3143, 2.8, 17.5596, 38.52073),
    2: (5.0, 11.3913, 6.6779, 9.7043, 58.531348),
    3: (1.3, 0.9789, 11.6965, 1.8, 93.2101),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.7357e-05, 5.7162e-08, -4.3206e-10, 6.8099e-12, -3.6933e-14),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (128.299, 2.2, 1.7432),  # 1
        (26.7779, 7.129, None),
        (-528.9392, 1.85, 1.757),
        (45.9331, 0.15, None),
        (36.1113, 4.5, 1.84666),  # 5
        (129.7053, d6, None),
        (113.0451, 1.9, 1.48749),
        (59.0568, d8, None),
        (46.8154, 1.5, 1.84666),
        (21.9319, 6.55, 1.713),  # 10
        (-84.4078, 0.15, None),
        (24.5421, 4.8, 1.48749),
        (374.482, d13, None),
        (0.0, 1.1, None),
        (-108.0777, 3.5, 1.80518),  # 15
        (-18.5338, 1.4, 1.762),
        (41.3196, d17, None),
        (99.4556, 4.0, 1.53996),
        (-36.5275, 0.15, None),
        (-66.4615, 1.6, 1.80518),  # 20
        (50048.7656, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
