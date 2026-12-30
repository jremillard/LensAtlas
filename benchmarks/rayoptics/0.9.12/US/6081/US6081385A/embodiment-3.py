"""Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (1.5, 23.521, 9.281, 2.5, 30.0972),
    2: (26.164, 11.891, 2.619, 18.435, 41.98266),
    3: (50.362, 1.4, 0.717, 36.253, 36.18289),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    20: (0.0, 1.8678882e-05, -4.7853636e-08, 3.7470232e-10, 1.1785832e-11, -1.6578337e-13, 0.0, 0.0),
    25: (0.0, 6.5904779e-06, -1.3944774e-07, -9.4140733e-09, -2.3493494e-11, 1.4565145e-12, 2.5270598e-14, -3.7388998e-16),
    26: (0.0, 4.9504291e-05, 4.7600063e-07, -1.7908974e-08, -5.5364564e-11, 3.2457935e-12, 3.2959983e-14, -6.2440082e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (80.048, 1.029, 1.80518),  # 1
        (57.119, 6.629, 1.4931),
        (-686.945, 0.1, None),
        (51.762, 4.088, 1.4931),
        (135.089, d5, None),  # 5
        (77.308, 0.878, 1.691),
        (14.185, 6.17, None),
        (-48.588, 0.8, 1.7545),
        (73.917, 0.1, None),
        (23.819, 3.65, 1.75),  # 10
        (-75.534, 2.701, None),
        (-29.293, 0.8, 1.7545),
        (78.141, d13, None),
        (0.0, 0.1, None),
        (24.193, 2.713, 1.5168),  # 15
        (-47.408, 0.1, None),
        (21.182, 3.254, 1.48749),
        (65.015, 1.65, None),
        (-92.53, 0.8, 1.84666),
        (42.252, d20, None),  # 20
        (17.163, 4.056, 1.51742),
        (-46.62, 0.1, None),
        (87.349, 1.175, 1.80518),
        (509.458, 0.965, None),
        (138.258, 0.8, 1.85),  # 25
        (19.662, 0.672, None),
        (27.113, 0.8, 1.6228),
        (22.689, d28, None),
        (31.045, 1.968, 1.85),
        (41.969, d30, None),  # 30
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
