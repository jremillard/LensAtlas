"""Zoom lens, 10 elements, 3.76 to 74.1 mm, f/1.7 to 3.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (0.698, 20.883, 10.803, 4.0, 4.53411),
    2: (16.462, 5.118, 5.497, 9.306, 4.506593),
    3: (20.567, 1.014, 12.043, 2.76, 4.541722),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.41242, -0.000116009, -3.17744e-09, -4.61887e-09, 7.78337e-11),
    14: (-16.27, 0.0, 0.0, 0.0, 0.0),
    15: (1.3788, 8.962e-05, -1.9339e-08, 2.1639e-08, 1.3534e-10),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (47.047, 1.0, 1.84666),  # 1
        (24.124, 5.45, 1.60311),
        (-115.16, 0.15, None),
        (20.415, 3.0, 1.62041),
        (51.876, d5, None),  # 5
        (45.627, 0.7, 1.8061),
        (6.608, 2.529, None),
        (-8.646, 0.7, 1.72),
        (6.283, 2.4, 1.80518),
        (92.981, d10, None),  # 10
        (0.0, 0.85, None),
        (9.332, 2.9, 1.49176),
        (89.083, d13, None),
        (30.888, 1.5, 1.49176),
        (26.841, 0.5, None),  # 15
        (11.0, 0.7, 1.84666),
        (5.585, 3.1, 1.6968),
        (-37.41, d18, None),
        (0.0, 2.16, 1.51633),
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
