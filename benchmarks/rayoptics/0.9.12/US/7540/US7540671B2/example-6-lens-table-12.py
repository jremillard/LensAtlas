"""Zoom lens, 7 elements, 3 to 9 mm, f/2.8 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.15  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14, d16
    1: (7.57, 0.37, 1.44, 1.96, 0.710965),
    2: (1.59, 0.66, 1.79, 3.15, 0.713311),
    3: (0.74, 3.8, 6.68, 0.1, 0.708963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.893, 0.00145261, 0.000141038, -7.01509e-06, 4.11221e-07),
    6: (0.128, 1.53677e-05, -8.68099e-05, 0.000250336, -3.99233e-05),
    8: (-2.777, -0.00228635, -0.000533394, -0.000151884, 0.0),
    12: (0.0, 0.00230056, -0.000145665, 2.87717e-05, 0.0),
    14: (-2.859, -0.000127245, -4.60322e-05, -3.26441e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, 1.51633),  # 1
        (2.95, 2.52, None),
        (5.433, 0.8, 1.84666),
        (6.933, d4, None),
        (0.0, 0.1, None),  # 5
        (3.215, 0.81, 1.58313),
        (-88.64, 0.1, None),
        (5.867, 0.74, 1.788),
        (-8.024, 0.6, 1.68893),
        (2.566, d10, None),  # 10
        (7.991, 0.6, 1.497),
        (27.21, d12, None),
        (-29.417, 0.99, 1.497),
        (-5.069, d14, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
