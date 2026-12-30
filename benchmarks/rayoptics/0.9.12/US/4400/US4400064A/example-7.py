"""Zoom lens, 7 elements, 100 to 188.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14
    1: (107.19, 115.673212),
    2: (45.04, 138.521332),
    3: (2.73, 167.909931),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.0417e-07, -8.5999e-11, 1.853e-14, -1.8008e-17),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-16991.59, 7.77, 1.49171),  # 1
        (57.51, 23.97, None),
        (82.06, 11.11, 1.69895),
        (122.2, d4, None),
        (109.53, 7.5, 1.60311),  # 5
        (-1134.03, 0.41, None),
        (61.57, 8.93, 1.51633),
        (164.84, 5.95, None),
        (70.0, 6.45, 1.51633),
        (113.31, 7.01, None),  # 10
        (22608.78, 8.57, 1.80518),
        (48.66, 12.66, None),
        (179.72, 6.77, 1.6668),
        (-140.8, d14, None),  # 14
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
