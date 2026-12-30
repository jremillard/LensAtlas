"""Zoom projection lens, 12 elements, 15.89 to 30.71 mm, f/2.29 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d9, d21, d23
    1: (1.04, 24.21, 34.0, 0.4941502),
    2: (4.75, 8.74, 45.76, 0.4843846),
    3: (1.03, 1.06, 57.15, 0.4788924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.3702, 4.32741e-05, -6.68948e-08, 6.87975e-10, -3.55397e-12, 1.18517e-14),
    9: (0.0, -8.05874e-06, -2.48952e-08, 5.0812e-11, -4.41644e-13, 0.0),
    16: (114.638, 2.88199e-05, 1.66005e-08, 4.17357e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (151.594, 2.54, 1.48749),  # 1
        (-499.017, d2, None),
        (30.039, 2.0, 1.80139),
        (12.514, 6.2, None),
        (-29.641, 6.99, 1.801),  # 5
        (24.636, 11.43, 1.7552),
        (-28.577, 1.53, None),
        (-14.973, 3.5, 1.80139),
        (-23.624, d9, None),
        (29.684, 4.91, 1.48749),  # 10
        (-113.199, 0.2, None),
        (37.486, 3.78, 1.497),
        (-363.941, 3.55, None),
        (-40.014, 4.44, 1.7725),
        (22.765, 4.79, 1.5067),  # 15
        (-167.955, 0.2, None),
        (35.39, 6.79, 1.48749),
        (-26.441, 1.19, None),
        (979.708, 1.2, 1.8042),
        (19.704, 7.71, 1.48749),  # 20
        (-45.079, d21, None),
        (0.0, 3.0, 1.48736),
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
