"""Zoom lens, 7 elements, 5.85 to 16.5 mm, f/2.72 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (14.546, 4.6306, 1.159476),
    2: (10.6063, 6.7634, 1.05612),
    3: (2.8148, 17.6239, 0.894594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.6716, -4.722e-05, -5.3446e-06, 3.4442e-07, -7.9591e-09),
    15: (-1.0, -0.00074874, 1.8052e-05, -9.0479e-07, 1.8043e-08),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (51.5415, 1.59, 1.834),  # 1
        (9.1437, 2.0, None),
        (-34.7858, 1.09, 1.804),
        (12.9922, 1.0, None),
        (14.2095, 2.5, 1.80518),  # 5
        (-65.2003, d6, None),
        (0.0, 0.4, None),
        (11.1099, 3.0, 1.58913),
        (-18.5397, 0.1, None),
        (7.2938, 2.5, 1.74399),  # 10
        (-9.1514, 1.5, 1.7215),
        (4.0867, 1.14, None),
        (0.0, d13, None),
        (900.2833, 2.5, 1.58913),
        (-8.8221, 0.6, None),  # 15
        (0.0, 2.3, 1.54437),
        (0.0, 0.33, None),
        (0.0, 0.6, 1.51633),
        (0.0, d19, None),  # 19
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
