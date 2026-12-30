"""Zoom lens for a video camera, 8 elements, 7 to 21 mm, f/2.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.8, 12.193, 1.0001),
    2: (6.908, 1.543, 5.305, 1.0003),
    3: (11.938, 0.8, 1.018, 0.9998),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -0.0016764, -3.8003e-05, -9.3538e-06),
    17: (0.0, 0.00013601, 7.0434e-07, 5.0752e-07),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (18.439, 0.8998, 1.84666),  # 1
        (14.3787, 0.3118, None),
        (15.3025, 3.6506, 1.6968),
        (392.24, d4, None),
        (64.2719, 0.7, 1.6968),  # 5
        (9.0376, 1.2095, None),
        (-25.8962, 0.6998, 1.617),
        (10.5476, d8, None),
        (12.5906, 1.5998, 1.84666),
        (46.3284, d10, None),  # 10
        (0.0, 0.7998, None),
        (47.137, 1.3673, 1.72),
        (-34.7454, 0.6998, None),
        (-7.3337, 0.7999, 1.80518),
        (0.0, 0.03, None),  # 15
        (29.2316, 3.2412, 1.6935),
        (-5.2238, 10.41, None),
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),  # 20
        (0.0, 0.45, 1.51633),
        (0.0, d22, None),  # 22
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
