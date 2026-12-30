"""Zoom lens, 5 elements, 39.01 to 82.57 mm, f/4.4 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (8.58, 9.62, 15.12946),
    2: (7.24, 3.38, 38.26011),
    3: (6.22, 0.22, 62.92177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.5413, -4.986e-06, 8.155e-07, 1.223e-08, 9.304e-11, 7.065e-14, -1.363e-14),
    2: (-0.2056, 2.179e-05, 9.499e-07, 8.386e-09, 1.231e-10, 4.337e-13, -1.015e-14),
    5: (-0.9713, -7.737e-06, -2.031e-07, -5.159e-10, 4.186e-12, 3.886e-14, -2.251e-15),
    8: (-0.7335, 1.409e-05, -6.753e-08, -2.022e-10, -4.991e-12, -1.114e-14, 6.112e-16),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-17.45, 2.08, 1.5387),  # 1
        (-19.5, d2, None),
        (36.3, 1.5, 1.5949),
        (12.02, 6.3, 1.4938),
        (-15.06, d5, None),  # 5
        (-32.92, 2.5, 1.5949),
        (-18.64, 3.42, None),
        (-12.39, 2.0, 1.4938),
        (42.68, d9, None),  # 9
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
out["back_1"] = None  # this program cannot calculate it
out["back_2"] = None  # this program cannot calculate it
out["back_3"] = None  # this program cannot calculate it
print(json.dumps(out))
