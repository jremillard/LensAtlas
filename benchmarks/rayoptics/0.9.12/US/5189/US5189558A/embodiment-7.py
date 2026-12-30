"""Zoom lens, 10 elements, 6.9 to 38.799 mm, f/1.44 to 2.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d21
    1: (0.6, 8.329, 4.044, 3.464, 0.1243633),
    2: (9.34, 3.958, 2.5, 5.008, 0.1253802),
    3: (15.258, 1.0, 5.508, 2.0, 0.123626),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00025905, -2.3436e-06, 6.2261e-09),
    18: (0.0, -0.0003954, -6.9335e-06, -1.1826e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (33.6905, 1.2, 1.84666),  # 1
        (20.4286, 4.4, 1.60311),
        (-283.3472, 0.15, None),
        (20.9192, 3.1, 1.60311),
        (70.172, d5, None),  # 5
        (107.127, 0.8, 1.8061),
        (5.7148, 2.2, None),
        (-8.3221, 0.7, 1.60738),
        (7.8205, 2.1, 1.84666),
        (-126.6923, d10, None),  # 10
        (0.0, 1.5, None),
        (9.2402, 3.8, 1.58913),
        (-62.7605, 0.15, None),
        (9.0124, 4.1, 1.58913),
        (-69.0295, 0.15, None),  # 15
        (26.1836, 0.8, 1.84666),
        (5.1686, d17, None),
        (6.7364, 4.0, 1.48749),
        (-21.1553, d19, None),
        (0.0, 6.0, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
