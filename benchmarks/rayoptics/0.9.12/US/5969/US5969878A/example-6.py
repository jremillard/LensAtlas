"""Zoom lens, 9 elements, 5.2 to 15.19 mm, f/2.8 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (16.08, 0.47, 1.0, 5.367833),
    2: (6.38, 4.0, 2.11, 5.36901),
    3: (1.6, 14.91, 1.0, 5.374722),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.89517, 0.000118073, -6.5843e-06, 4.00323e-07, -8.35432e-09),
    8: (-0.68465, -1.158357e-05, -3.32933e-05, 4.15334e-06, -1.82058e-07),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (17.091, 0.8, 1.6968),  # 1
        (6.455, 2.47, None),
        (132.708, 0.8, 1.6968),
        (9.063, 1.06, None),
        (11.341, 1.43, 1.82027),  # 5
        (43.745, d6, None),
        (0.0, 0.5, None),
        (10.324, 1.57, 1.58313),
        (-49.518, 0.1, None),
        (5.529, 1.12, 1.744),  # 10
        (6.711, 1.31, None),
        (16.475, 0.8, 1.80835),
        (5.254, 1.33, None),
        (-15.225, 1.03, 1.48749),
        (-9.451, 0.1, None),  # 15
        (10.33, 1.41, 1.48749),
        (-1127.04, d17, None),
        (24.171, 1.23, 1.48749),
        (-35.417, d19, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, 1.1, 1.54072),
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
