"""Zoom projection lens, 13 elements, focal length 1 to 1.6, f/1.65 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13, d22, d26
    1: (1.15, 1.59, 0.12, 0.03, 0.01422834),
    2: (0.57, 1.1, 0.68, 0.54, 0.0001561698),
    3: (0.38, 0.73, 0.96, 0.82, -0.003726531),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-101.0, 0.009534, 0.09374, 0.3745, -0.8921, 0.826, -0.1436, -0.3621, 0.1423, 0.2088, -0.03918, -0.169, 0.08178),
    4: (-1.004, 0.001181, 0.2265, -0.4117, 1.024, -1.238, 0.05493, 0.8004, 0.03007, -0.4563, -0.1564, 0.303, -0.06233),
    14: (0.0, 0.0, -0.2855, 0.0, 0.633, -1.355, 0.0, 1.311, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -0.2316, 0.0, 0.6133, -1.303, 0.0, 1.161, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (2.423, 0.18, 1.713),  # 1
        (1.463, 0.4, None),
        (-89.125, 0.2, 1.491),
        (4.626, 0.74, None),
        (-2.054, 0.09, 1.4875),  # 5
        (2.583, d6, None),
        (30.664, 0.2, 1.834),
        (-5.564, 0.02, None),
        (3.155, 0.43, 1.834),
        (-3.155, 0.09, 1.8467),  # 10
        (-21.764, d11, None),
        (2.446, 0.19, 1.5891),
        (-8.882, d13, None),
        (-11.412, 0.09, 1.8035),
        (2.014, 0.16, None),  # 15
        (-4.567, 0.13, 1.5891),
        (-1.706, 0.02, None),
        (-1.405, 0.07, 1.7552),
        (2.036, 0.38, 1.497),
        (-2.036, 0.12, None),  # 20
        (8.731, 0.36, 1.7234),
        (-2.011, d22, None),
        (6.632, 0.25, 1.618),
        (-5.078, 0.72, None),
        (0.0, 1.52, 1.5163),  # 25
        (0.0, d26, None),  # 26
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
