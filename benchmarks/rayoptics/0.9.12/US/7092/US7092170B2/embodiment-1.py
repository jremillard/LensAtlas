"""Zoom lens, 7 elements, 8.119 to 23.244 mm, f/2.87 to 5.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (18.31, 6.21, 4.16, 0.79),
    2: (8.63, 12.49, 3.76, 0.8),
    3: (1.99, 23.05, 3.87, 0.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.697, 7.6575e-06, -1.68254e-12, -1.42325e-15, -8.4969e-12),
    6: (9.778, -0.000432998, -5.71365e-06, -4.7078e-08, -6.55631e-09),
    7: (-29.058, -0.000146704, 1.20833e-06, 7.61198e-08, 2.82407e-09),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, 1.77377),  # 1
        (7.49, 2.72, None),
        (13.222, 2.11, 1.80518),
        (38.308, d4, None),
        (0.0, 0.8, None),  # 5
        (16.536, 1.77, 1.7433),
        (-41.171, 0.02, None),
        (5.596, 2.48, 1.51633),
        (16.03, 1.02, 1.80518),
        (4.623, 1.02, None),  # 10
        (1319.76, 1.43, 1.51633),
        (-24.853, d12, None),
        (37.064, 2.07, 1.744),
        (-36.893, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.55, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
