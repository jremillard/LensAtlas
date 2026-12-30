"""Zoom lens, 8 elements, 5.06 to 24.29 mm, f/3.03 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d8, d14, d16
    1: (0.72, 11.55, 2.78, 2.78),
    2: (4.69, 4.15, 7.77, 2.99),
    3: (12.81, 0.93, 10.07, 3.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.36696e-21, -3.07965e-07, 1.40121e-09, 8.27669e-11),
    2: (0.0, 1.06767e-05, -7.16715e-07, 1.70324e-08, -3.34505e-11),
    3: (0.0, 4.52338e-05, 1.74362e-06, -8.2088e-08, 1.09382e-09),
    4: (0.0, -5.26435e-05, 9.38403e-06, -4.26308e-07, 1.16873e-08),
    8: (-3.68, -0.000258689, 7.09681e-06, -7.55479e-07, 1.66474e-08),
    10: (0.0, -0.000826225, 2.4265e-05, -2.03186e-06, 2.44772e-07),
    11: (0.0, 0.000651537, 4.56976e-05, -3.582e-06, 4.02796e-07),
    15: (0.0, 8.11366e-05, 1.01901e-05, -3.84282e-07, 5.3361e-09),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (17.636, 3.46, 1.497),  # 1
        (1651.373, d2, None),
        (-89.845, 0.82, 1.883),
        (6.252, 2.41, None),
        (36.538, 2.14, 1.94595),  # 5
        (-20.686, 0.2, None),
        (-15.473, 0.7, 1.883),
        (-705.49, d8, None),
        (0.0, 0.1, None),
        (5.371, 2.7, 1.58913),  # 10
        (-12.63, 0.1, None),
        (4.84, 1.3, 1.59201),
        (8.993, 0.8, 2.0017),
        (3.169, d14, None),
        (-175.389, 2.05, 2.0017),  # 15
        (-15.339, d16, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.36, None),  # 20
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
