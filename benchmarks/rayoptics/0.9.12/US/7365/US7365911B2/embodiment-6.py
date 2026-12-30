"""Zoom lens, 11 elements, 6.41 to 30.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22, d26
    1: (0.6, 10.658, 7.255, 6.224, 2.5, 0.606628),
    2: (5.73, 5.528, 4.087, 5.73, 6.163, 0.584493),
    3: (9.858, 1.4, 0.7, 1.565, 13.714, 0.620259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -0.00019059, -3.3944e-06, 6.6947e-07, -4.0514e-08),
    20: (0.0, 0.00086687, 2.7388e-05, -9.373e-07, 8.113e-08),
    21: (0.0, -7.5464e-05, 1.1641e-05, -2.3219e-06, -3.6095e-08),
    22: (0.0, -2.6893e-05, 2.3259e-05, -2.667e-06, -8.7901e-08),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (99.277, 0.6, 1.84666),  # 1
        (16.919, 2.11, None),
        (0.0, 12.29, 1.84666),
        (0.0, 0.2, None),
        (37.906, 2.09, 1.497),  # 5
        (-21.81, 0.2, None),
        (16.823, 1.51, 1.66672),
        (138.932, d8, None),
        (-57.041, 0.5, 1.7725),
        (10.172, 0.96, None),  # 10
        (-25.719, 0.5, 1.7725),
        (7.756, 1.29, 1.92286),
        (26.436, d13, None),
        (0.0, 0.6, None),
        (8.664, 1.12, 1.58913),  # 15
        (21.284, d16, None),
        (6.705, 1.35, 1.497),
        (11.939, 2.65, 1.84666),
        (5.04, 2.62, 1.58913),
        (-214.4, d20, None),  # 20
        (13.291, 1.2, 1.525),
        (8.031, d22, None),
        (0.0, 1.48, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 25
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
