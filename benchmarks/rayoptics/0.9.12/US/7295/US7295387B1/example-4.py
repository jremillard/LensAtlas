"""Zoom lens, 12 elements, 5.1 to 29.4 mm, f/2.96 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d16, d20
    1: (0.5, 10.4, 5.1, 1.0),
    2: (6.1, 4.8, 2.6, 3.4),
    3: (10.4, 0.5, 0.2, 5.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000767, -1.15e-05, 8.18e-08, 0.0),
    7: (0.0, 0.000854, 1.62e-05, 5.77e-07, 0.0),
    16: (0.0, 9.53e-05, 2.01e-05, -4.61e-06, 3.69e-07),
    19: (0.0, 0.00166, -0.000125, 1.37e-06, 0.0),
    20: (0.0, 0.0042, -2.46e-05, 5.03e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (72.91, 0.8, 1.833),  # 1
        (24.95, 3.01, 1.733),
        (-88.4, 0.1, None),
        (14.5, 1.79, 1.659),
        (30.07, d5, None),  # 5
        (63.22, 0.75, 1.773),
        (7.36, 2.68, None),
        (-8.19, 0.7, 1.773),
        (8.49, 0.01, 1.514),
        (8.49, 1.35, 1.833),  # 10
        (-101.05, d11, None),
        (0.0, 0.5, None),
        (10.71, 1.58, 1.722),
        (-18.1, 0.01, 1.514),
        (-18.1, 1.0, 1.847),  # 15
        (95.26, d16, None),
        (5.58, 3.13, 1.7),
        (-23.43, 0.1, None),
        (-95.4, 1.0, 1.847),
        (9.41, d20, None),  # 20
        (0.0, 3.4, 1.517),
        (0.0, 4.61, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
