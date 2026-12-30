"""Zoom lens, 7 elements, 40 to 98 mm, f/4.1 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d12, d16
    1: (12.238, 5.046, 9.54, 14.77116),
    2: (5.754, 5.046, 5.401, 30.995604),
    3: (2.101, 1.046, 2.5, 57.247216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 1.0373e-05, 1.0681e-07, -3.185e-09, 4.591e-11, -2.1619e-13),
    6: (0.0, -6.5323e-05, -8.9345e-07, -8.7765e-09, 5.1935e-11, -1.0888e-12),
    7: (0.0, -9.2872e-05, -5.8409e-07, -1.9615e-09, 4.2039e-11, 1.0855e-13),
    9: (0.0, 5.9177e-05, -6.1332e-07, -2.985e-09, 1.9471e-11, 6.2259e-13),
    13: (0.0, 5.1473e-05, -4.2616e-07, 1.2684e-08, -4.2975e-11, -3.1709e-13),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (214.4, 1.449, 1.72),  # 1
        (19.024, 1.59, None),
        (18.204, 5.5, 1.66446),
        (45.212, d4, None),
        (0.0, d5, None),  # 5
        (13.831, 3.5, 1.60311),
        (-5359.917, 1.2, None),
        (-156.961, 3.0, 1.84666),
        (15.633, 0.9, None),
        (23.142, 3.6, 1.65446),  # 10
        (-23.478, 1.0, None),
        (0.0, d12, None),
        (-60.107, 3.5, 1.5834),
        (-18.746, 2.902, None),
        (-11.433, 1.56, 1.713),  # 15
        (567.028, d16, None),  # 16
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
