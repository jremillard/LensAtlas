"""Zoom lens, 9 elements, 2.378 to 6.854 mm, f/2.36 to 3.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.12  # no value depends on it

POSITIONS = {  # d7, d15
    1: (9.3, 0.54),
    2: (3.79, 2.72),
    3: (0.54, 6.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00274462, 6.30526e-09, -7.64294e-06, -5.31771e-07),
    9: (0.0, -0.00128741, -0.000141016, 6.14338e-05, -9.42124e-06),
    16: (0.0, -0.00349985, 0.00035156, -6.00944e-05, 4.17522e-06),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (16.595, 0.6, 1.6968),  # 1
        (5.379, 1.31, None),
        (14.644, 0.52, 1.7859),
        (4.611, 0.05, 1.52555),
        (3.785, 1.48, None),  # 5
        (6.675, 1.21, 1.80518),
        (17.397, d7, None),
        (0.0, 0.51, None),
        (16.657, 0.87, 1.60311),
        (-7.02, 0.27, None),  # 10
        (2.842, 1.93, 1.61272),
        (-48.288, 0.27, 1.74077),
        (2.086, 1.19, None),
        (-11.321, 0.74, 1.51633),
        (-5.077, d15, None),  # 15
        (21.219, 1.34, 1.56384),
        (-5.168, 2.28, None),  # 17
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
