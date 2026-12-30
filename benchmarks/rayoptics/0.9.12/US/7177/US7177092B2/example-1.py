"""Zoom lens, 13 elements, 5.91 to 57.59 mm, f/2.8 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d18, d20, d23
    1: (1.2, 22.56, 1.0, 1.83, 6.29),
    2: (18.14, 6.1, 3.78, 5.24, 9.79),
    3: (38.87, 1.0, 7.81, 10.83, 5.36),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -9.09899e-05, -2.71551e-07, -1.02468e-08),
    14: (0.0, -0.000109972, 2.07929e-07, -6.09196e-09),
    21: (0.0, -3.43303e-05, 3.23131e-07, -7.08478e-09),
}  # fmt: skip


def rows(d5, d12, d18, d20, d23):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (50.32, 2.5, 1.84666),  # 1
        (37.046, 6.0, 1.48749),
        (253.141, 0.2, None),
        (41.496, 4.5, 1.497),
        (177.181, d5, None),  # 5
        (95.957, 1.2, 1.7725),
        (9.485, 2.44, None),
        (35.617, 0.88, 1.7725),
        (9.424, 2.18, None),
        (115.923, 0.88, 1.48749),  # 10
        (15.753, 2.85, 1.80518),
        (-1058.871, d12, None),
        (0.0, 1.0, None),
        (16.364, 2.84, 1.58313),
        (-79.276, 4.01, None),  # 15
        (26.464, 0.8, 1.84666),
        (12.209, 3.12, 1.497),
        (-15.92, d18, None),
        (22.483, 2.09, 1.48749),
        (8.657, d20, None),  # 20
        (11.234, 2.7, 1.58313),
        (-4066.203, 1.13, 1.84666),
        (55.243, d23, None),
        (0.0, 0.96, 1.51633),
        (0.0, 1.28, 1.54771),  # 25
        (0.0, 0.64, None),
        (0.0, 0.4, 1.51633),
        (0.0, 1.0, None),  # 28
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
