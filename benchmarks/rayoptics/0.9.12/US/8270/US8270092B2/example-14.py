"""Projection zoom lens, 12 elements, 1 to 1.66 mm, f/1.7 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d20, d24
    1: (1.541, 1.427, 0.261, 0.034, -0.0009737933),
    2: (0.902, 0.799, 0.91, 0.646, -0.001098321),
    3: (0.689, 0.29, 1.249, 1.027, -0.001243937),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    1: (-5.5711, 0.1943, 0.27224, -0.80311, 0.69534, -0.2057, -0.049217, 0.019899, 0.027586, -0.006714, -0.01024, 0.004326, -3.23e-05, -1.08e-05, 4.578e-06, 9.842e-06),
    2: (0.0, 0.24642, -0.07415, 0.10135, -0.38202, 0.22104, 0.13004, -0.069417, -0.044853, -0.03032, 0.05251, -0.01265, -8.46e-06, -1.12e-05, -8.254e-06, -6.193e-06),
}  # fmt: skip


def rows(d4, d8, d10, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-4.086, 0.235, 1.491),  # 1
        (0.0, 0.651, None),
        (-3.608, 0.087, 1.6127),
        (1.783, d4, None),
        (-1395.293, 0.189, 1.834),  # 5
        (-4.704, 0.018, None),
        (2.208, 0.198, 1.834),
        (5.716, d8, None),
        (2.473, 0.198, 1.4875),
        (-17.278, d10, None),  # 10
        (-3.337, 0.057, 1.7174),
        (1.177, 0.204, 1.6031),
        (2.547, 0.062, None),
        (21.938, 0.179, 1.67),
        (-1.985, 0.095, None),  # 15
        (-1.072, 0.068, 1.8467),
        (3.278, 0.394, 1.6204),
        (-1.585, 0.038, None),
        (13.382, 0.317, 1.8467),
        (-2.338, d20, None),  # 20
        (3.71, 0.29, 1.6031),
        (-6.297, 0.716, None),
        (0.0, 1.507, 1.5163),
        (0.0, d24, None),  # 24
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
