"""Zoom lens for a video camera, f = 3.756 to 35.177 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18
    1: (0.5, 9.187, 5.093, 1.0),
    2: (6.821, 2.866, 1.568, 4.525),
    3: (8.887, 0.8, 5.093, 1.0),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0437945, 0.000338447, -0.000142403),
    12: (-0.989145, -0.000610688, 8.76101e-06),
    13: (-3.84511, -7.13442e-05, -2.74903e-06),
    17: (0.307495, -0.0004394, -3.24801e-05),
}  # fmt: skip


def rows(d5, d10, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (33.964, 0.65, 1.80518),  # 1
        (13.288, 4.3, 1.60311),
        (-55.675, 0.15, None),
        (10.628, 2.25, 1.6968),
        (29.325, d5, None),  # 5
        (29.325, 0.5, 1.7725),
        (3.48, 1.7, None),
        (-5.161, 0.55, 1.66547),
        (3.881, 1.55, 1.80518),
        (110.411, d10, None),  # 10
        (0.0, 0.85, None),
        (5.465, 2.9, 1.60602),
        (-8.743, 0.1, None),
        (12.309, 1.4, 1.60602),
        (-350.0, 0.5, 1.84666),  # 15
        (5.504, d16, None),
        (6.705, 2.0, 1.5145),
        (-70.043, d18, None),
        (0.0, 3.6, 1.51633),
        (0.0, 1.025763, None),  # 20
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
