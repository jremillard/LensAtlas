"""Zoom lens, 10 elements, 3.99 to 77.7 mm, f/1.74 to 3.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (0.641, 25.891, 11.335, 4.0, 4.242622),
    2: (20.516, 6.015, 5.758, 9.577, 4.274459),
    3: (25.543, 0.988, 12.623, 2.712, 4.24705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.2786, -9.47288e-05, 7.40295e-08, -7.294e-10, -2.93142e-11),
    17: (4.6937, -3.89223e-05, 1.19931e-06, -2.16481e-08, -2.34775e-10),
    18: (-58.698, 5.28317e-05, 4.31024e-06, -2.1639e-07, 2.84242e-09),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (54.923, 1.0, 1.84666),  # 1
        (28.108, 4.75, 1.60311),
        (-149.873, 0.12, None),
        (24.418, 2.85, 1.62041),
        (64.511, d5, None),  # 5
        (37.66, 0.55, 1.834),
        (7.181, 2.925, None),
        (-9.001, 0.55, 1.72),
        (8.908, 2.55, 1.84666),
        (-102.083, d10, None),  # 10
        (0.0, 0.75, None),
        (10.681, 3.2, 1.49176),
        (52.009, d13, None),
        (12.332, 0.55, 1.84666),
        (6.405, 3.25, 1.713),  # 15
        (-47.893, 1.1, None),
        (-32.965, 1.65, 1.49176),
        (-43.56, d18, None),
        (0.0, 2.9, 1.51633),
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
