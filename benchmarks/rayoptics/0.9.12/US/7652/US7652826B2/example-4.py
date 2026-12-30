"""Zoom lens, 5 elements, 5.8 to 22.2 mm, f/2.95 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (17.07, 1.56, 6.64),
    2: (5.95, 1.56, 11.02),
    3: (0.49, 1.57, 19.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000398131, 5.35977e-06, -5.75098e-07, 6.89098e-09),
    6: (-0.272, -5.88555e-07, 5.16624e-06, 6.09708e-07, 0.0),
    8: (0.0, 0.000438763, -3.60378e-05, -1.51518e-06, 0.0),
    10: (2.233, 0.000388532, -7.90831e-06, -2.2224e-05, 2.80129e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-44.119, 0.7, 1.883),  # 1
        (6.743, 2.11, None),
        (13.925, 1.48, 2.00069),
        (67.476, d4, None),
        (0.0, 0.0, None),  # 5
        (3.809, 3.42, 1.497),
        (-13.13, 1.14, 2.00069),
        (-19.141, 0.1, None),
        (0.0, d9, None),
        (-4.878, 0.7, 1.90366),  # 10
        (-8.942, d11, None),
        (0.0, 0.5, 1.53996),
        (0.0, 0.5, None),
        (0.0, 0.49, 1.51633),
        (0.0, 0.58, None),  # 15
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
