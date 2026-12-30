"""Zoom lens, 9 elements, 6.45 to 31.04 mm, f/3.33 to 4.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d10, d15, d20, d22
    1: (0.7, 13.23, 12.75, 3.92, 9.51),
    2: (7.92, 6.01, 5.38, 11.12, 9.64),
    3: (13.43, 0.5, 0.5, 20.46, 5.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.97943e-05, 8.78312e-09, -1.52761e-09, 1.68295e-11),
    8: (0.0, -0.000595118, -1.34035e-06, 8.79934e-08, -6.98166e-09),
    16: (0.0, -8.93128e-05, -1.02e-06, 1.30104e-08, -1.31039e-09),
    17: (0.0, 7.57998e-05, 3.06543e-07, -6.69238e-08, 4.94863e-12),
    22: (0.0, 8.1879e-05, -2.10127e-06, 5.26978e-08, 1.12678e-10),
}  # fmt: skip


def rows(d6, d10, d15, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (210.412, 1.04, 1.84666),  # 1
        (13.741, 2.15, None),
        (0.0, 11.0, 1.801),
        (0.0, 0.2, None),
        (18.216, 2.73, 1.7433),  # 5
        (-24.364, d6, None),
        (-20.008, 1.0, 1.8061),
        (7.299, 1.37, None),
        (21.981, 1.78, 1.92286),
        (-108.452, d10, None),  # 10
        (0.0, 0.5, None),
        (0.0, 9.5, 1.834),
        (0.0, 0.17, None),
        (24.558, 1.4, 1.80518),
        (52.623, d15, None),  # 15
        (10.137, 4.19, 1.497),
        (-27.484, 1.79, None),
        (13.991, 2.32, 1.48749),
        (-91.86, 0.66, 1.80518),
        (7.838, d20, None),  # 20
        (27.168, 2.51, 1.52542),
        (-21.646, d22, None),
        (0.0, 0.75, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, 0.7, None),  # 26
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
