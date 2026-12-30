"""Zoom lens, 12 elements, 1 to 9.67 mm, f/1.66 to 2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d18, d22
    1: (0.14, 2.55, 1.35, 0.61, 0.7932528),
    2: (1.94, 0.75, 0.62, 1.34, 0.778544),
    3: (2.28, 0.41, 1.42, 0.54, 0.7929029),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-3.84075, -0.2266, -0.0847209, 0.817709, 1.22051, -6.42821),
    13: (-1.56685, 0.0248801, 0.00158914, -0.00208932, 0.00165441, 0.0),
    14: (2.93617, 0.0183007, 0.00875775, -0.00987352, 0.0045953, 0.0),
    17: (-12.5951, 0.125462, -0.104111, -0.017842, 0.137751, -0.0932434),
}  # fmt: skip


def rows(d5, d11, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (6.549, 0.19, 1.84666),  # 1
        (3.399, 1.01, 1.696797),
        (-103.267, 0.05, None),
        (3.12, 0.65, 1.696797),
        (8.39, d5, None),  # 5
        (7.257, 0.14, 1.882997),
        (1.026, 0.45, None),
        (-1.164, 0.22, 1.58913),
        (1.548, 0.06, None),
        (1.864, 0.36, 1.84666),  # 10
        (33.249, d11, None),
        (0.0, 0.22, None),
        (1.374, 0.89, 1.583126),
        (-5.165, 0.04, None),
        (1.981, 0.15, 1.92286),  # 15
        (1.225, d16, None),
        (2.137, 0.5, 1.496999),
        (-5.015, d18, None),
        (0.0, 0.44, 1.5168),
        (0.0, 0.18, 1.55232),  # 20
        (0.0, 0.21, 1.55671),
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
