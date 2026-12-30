"""Zoom lens for a video camera, 10 elements, 1 to 9.68 mm, f/1.66 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d15, d18, d22
    1: (0.12, 1.56, 0.31, 1.06, 1.07, 0.1227),
    2: (1.17, 0.48, 0.87, 0.71, 1.43, 0.1071),
    3: (2.62, 0.15, 0.17, 1.32, 0.82, 0.1173),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-1.61884, 0.0209017, 0.00798834, 0.0017075, -0.0015634),
    13: (-8.84974, 0.000109873, 0.0192843, -0.00295958, -0.00275818),
}  # fmt: skip


def rows(d5, d10, d11, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (7.331, 0.19, 1.84666),  # 1
        (3.495, 0.88, 1.696797),
        (-48.032, 0.04, None),
        (3.109, 0.58, 1.696797),
        (7.827, d5, None),  # 5
        (6.781, 0.12, 1.882997),
        (0.799, 0.42, None),
        (-1.219, 0.17, 1.583126),
        (1.219, 0.35, 1.84666),
        (27.743, d10, None),  # 10
        (0.0, d11, None),
        (1.261, 0.89, 1.583126),
        (-3.036, 0.04, None),
        (1.978, 0.13, 1.92286),
        (1.192, d15, None),  # 15
        (2.549, 0.74, 1.654115),
        (-1.181, 0.12, 1.84666),
        (-3.237, d18, None),
        (0.0, 0.38, 1.5168),
        (0.0, 0.15, 1.55232),  # 20
        (0.0, 0.18, 1.55671),
        (0.0, d22, None),  # 22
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
