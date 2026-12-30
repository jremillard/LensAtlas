"""Zoom lens, 11 elements, 5.1 to 49 mm, f/3 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d22
    1: (0.5, 4.405, 3.825, 1.304, 4.097626),
    2: (8.316, 3.516, 0.27, 1.101, 8.746073),
    3: (14.829, 0.405, 0.27, 0.25, 12.708923),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00065707, -0.00010951, -2.4808e-06, 0.0),
    11: (0.0, -0.0006263, -1.419e-05, -1.0333e-05, 0.0),
    13: (0.0, -0.0025164, -7.7037e-06, -1.3125e-06, 2.8986e-07),
    19: (0.0, 0.0035408, 0.00024692, -1.4905e-05, 0.0),
    20: (0.0, 0.0035055, 0.00038707, -1.4513e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (25.782, 0.5, 1.84787),  # 1
        (16.353, 2.96, 1.50343),
        (-72.101, 1.323, None),
        (14.971, 1.422, 1.48749),
        (35.704, d5, None),  # 5
        (14.96, 0.45, 1.7545),
        (4.355, 2.296, None),
        (-5.941, 0.45, 1.7545),
        (8.616, 0.106, None),
        (8.175, 0.84, 1.7985),  # 10
        (-33.928, d11, None),
        (0.0, d12, None),
        (6.977, 1.859, 1.583),
        (-8.739, 0.08, None),
        (12.838, 0.4, 1.84764),  # 15
        (4.911, 0.08, None),
        (4.942, 2.046, 1.48749),
        (-7.117, d18, None),
        (13.344, 0.45, 1.85),
        (4.086, 2.606, None),  # 20
        (6.109, 2.259, 1.56057),
        (12.219, d22, None),  # 22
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
