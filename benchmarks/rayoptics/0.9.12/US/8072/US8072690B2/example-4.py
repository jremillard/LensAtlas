"""Zoom projection lens, 14 elements, focal length 1 to 1.5, f/1.62 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d15, d24, d28
    1: (1.36, 2.24, 0.14, 0.03, -0.006111465),
    2: (0.62, 1.49, 1.06, 0.6, -0.01002615),
    3: (0.47, 1.18, 1.32, 0.8, -0.008401111),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-38.462, -0.001433, 0.2435, 0.01428, -0.3598, 0.3512, -0.04363, -0.1099, 0.01719, 0.03983, 0.001729, -0.01718, 0.004626),
    4: (0.006, -0.01894, 0.433, -0.514, 0.548, -0.3781, -0.01567, 0.1618, -0.001298, -0.06649, -0.002919, 0.0343, -0.01302),
    16: (0.0, 0.0, 0.07442, 0.0, -0.3366, 0.0, 0.4746, 0.0, -0.2832, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 0.0, 0.1194, 0.0, -0.3285, 0.0, 0.445, 0.0, -0.2642, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d15, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (4.899, 0.14, 1.5891),  # 1
        (1.711, 0.47, None),
        (-4.25, 0.23, 1.491),
        (-26.582, 0.32, None),
        (5.755, 0.11, 1.4875),  # 5
        (1.89, 0.59, None),
        (-2.444, 0.1, 1.4875),
        (-11.988, d8, None),
        (-124.819, 0.22, 1.834),
        (-6.283, 0.02, None),  # 10
        (3.845, 0.54, 1.834),
        (-3.522, 0.11, 1.8467),
        (-20.721, d13, None),
        (3.675, 0.2, 1.5891),
        (-12.348, d15, None),  # 15
        (-2.843, 0.11, 1.8035),
        (4.931, 0.12, None),
        (23.866, 0.24, 1.4875),
        (-1.805, 0.02, None),
        (-2.093, 0.08, 1.7552),  # 20
        (2.343, 0.4, 1.497),
        (-3.407, 0.23, None),
        (13.27, 0.42, 1.7234),
        (-2.364, d24, None),
        (8.589, 0.31, 1.5891),  # 25
        (-4.664, 0.85, None),
        (0.0, 1.81, 1.5163),
        (0.0, d28, None),  # 28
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
