"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.62 to 2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.125, 1.241, 0.158, 0.021, 0.01092377),
    2: (0.498, 1.044, 0.472, 0.525, 0.01111825),
    3: (0.342, 0.902, 0.602, 0.691, 0.01156673),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-45.091, 0.22536, -0.11346, -0.021071, 0.045134, 0.037777, -0.094121, 0.052811),
    2: (3.6585, 0.36042, -0.35955, 0.21647, -0.069602, -0.018838, -0.01897, 0.036918),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-3.608, 0.197, 1.491),  # 1
        (-9.417, 0.44, None),
        (-2.252, 0.062, 1.5163),
        (1.458, d4, None),
        (-13.519, 0.16, 1.834),  # 5
        (-3.039, 0.009, None),
        (1.587, 0.202, 1.713),
        (4.65, d8, None),
        (1.574, 0.26, 1.6385),
        (-11.321, d10, None),  # 10
        (-2.112, 0.043, 1.8052),
        (1.436, 0.074, None),
        (-4.107, 0.107, 1.6968),
        (-1.254, 0.053, None),
        (-0.773, 0.065, 1.7552),  # 15
        (3.02, 0.265, 1.713),
        (-1.211, 0.155, None),
        (15.354, 0.206, 1.8052),
        (-2.134, d19, None),
        (2.732, 0.289, 1.6031),  # 20
        (-4.465, 0.539, None),
        (0.0, 1.025, 1.5163),
        (0.0, d23, None),  # 23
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
