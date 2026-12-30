"""Zoom lens, 11 elements, 5.82 to 65.24 mm, f/2.7 to 4.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d24, d26
    1: (1.26, 9.93, 5.14, 5.9, 7.39, 0.500925),
    2: (4.95, 4.45, 2.26, 10.79, 10.87, 0.499779),
    3: (17.69, 1.58, 0.54, 23.04, 3.21, 0.513201),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (8.21639, 0.000333593, -3.51908e-06, 2.69097e-08, 2.47456e-10, -5.92604e-12),
    15: (-0.648043, -4.60172e-05, -5.73108e-06, 6.34476e-07, -2.26301e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (30.692, 1.3, 1.805181),  # 1
        (20.116, 4.5, 1.496999),
        (-551.357, 0.15, None),
        (20.561, 2.8, 1.603112),
        (69.415, d5, None),  # 5
        (-31.487, 0.65, 1.882997),
        (6.992, 2.2, None),
        (0.0, 8.8, 2.0033),
        (0.0, 0.15, None),
        (-537.45, 0.55, 1.696797),  # 10
        (13.348, 0.4, None),
        (12.639, 1.35, 1.92286),
        (39.135, d13, None),
        (0.0, d14, None),
        (10.503, 2.3, 1.6779),  # 15
        (-82.375, 4.06, None),
        (16.478, 0.6, 1.92286),
        (8.18, 0.68, None),
        (27.076, 1.2, 1.603112),
        (-49.819, d20, None),  # 20
        (19.486, 2.75, 1.603112),
        (-15.448, 0.3, None),
        (-14.731, 0.55, 1.92286),
        (-20.601, d24, None),
        (0.0, 2.0, 1.51633),  # 25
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
