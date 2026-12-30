"""Zoom lens, 8 elements, 5.06 to 24.3 mm, f/3.38 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.67, 12.79, 2.79, 2.63),
    2: (4.59, 4.54, 8.12, 3.11),
    3: (15.71, 1.39, 8.57, 2.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.2084e-05, 7.76197e-08, -1.68487e-09, -1.05563e-11),
    5: (0.004, 0.000400902, -7.4687e-06, 7.98424e-08, -2.55494e-10),
    6: (-0.119, -0.000183831, 1.2746e-05, -1.17445e-06, 9.45337e-09),
    10: (-0.08, -0.00036441, 3.88128e-05, 3.87823e-06, 7.28414e-07),
    11: (0.0, 0.00177598, 8.31238e-05, 9.04999e-06, 1.61068e-06),
    15: (0.0, -4.62486e-05, 2.50668e-05, -1.31854e-06, 2.85912e-08),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (62.175, 0.8, 2.0017),  # 1
        (30.238, 0.1, None),
        (22.683, 2.74, 1.76802),
        (-70.003, d4, None),
        (-21.636, 0.87, 1.83481),  # 5
        (5.619, 2.02, None),
        (11.015, 2.12, 1.94595),
        (28.744, d8, None),
        (0.0, 0.1, None),
        (4.673, 2.61, 1.58913),  # 10
        (-14.486, 0.1, None),
        (6.566, 1.3, 1.6779),
        (28.591, 0.8, 2.00069),
        (3.627, d14, None),
        (13.996, 2.07, 1.7433),  # 15
        (-127.391, d16, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.35, None),  # 20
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
