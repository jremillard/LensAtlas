"""Projection zoom lens, 21 elements, 8.13 to 8.17 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d10, d12
    1: (10.007, 1.555, 70.608),
    2: (10.322, 1.697, 70.151),
    3: (9.53, 1.367, 71.272),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-38.4246, 0.000135449, 6.30816e-07, -5.76819e-08, 4.85972e-10, 7.00072e-12, -7.53663e-14, -4.96751e-16, 2.09991e-18, 1.71529e-20, -1.48557e-22, 1.54886e-23, 1.13311e-25, -2.62389e-27, -5.26786e-30, -3.35595e-31, 4.91953e-33, 0.0, 0.0),
    2: (0.6905, 0.000209884, -3.20217e-07, -4.33166e-08, -1.88248e-10, 1.63792e-12, 2.70949e-14, 9.82212e-16, 1.41999e-17, 6.04317e-20, -4.19937e-21, -6.26004e-23, 6.34369e-25, 1.42052e-26, -3.29401e-28, -6.43121e-30, -2.66288e-32, 2.54245e-33, 0.0),
    23: (2.286, 0.0, 2.64951e-06, 0.0, -6.98677e-09, 0.0, -2.94198e-13, 0.0, -6.61209e-16, 0.0, 6.89269e-20, 0.0, 6.49006e-22, 0.0, 7.84597e-25, 0.0, 1.16628e-27, 0.0, -1.42212e-30),
    24: (0.0, 0.0, 9.9197e-06, 0.0, -1.08993e-08, 0.0, -7.46212e-13, 0.0, 3.04687e-15, 0.0, 3.6224e-20, 0.0, 4.84323e-22, 0.0, -1.05254e-25, 0.0, -3.50649e-28, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d10, d12):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-78.215, 6.0, 1.5094),  # 1
        (120.775, d2, None),
        (66.35, 3.4, 1.8515),
        (34.2, 18.574, None),
        (223.6, 2.4, 1.8515),  # 5
        (32.2, 15.932, None),
        (-62.5, 2.2, 1.497),
        (82.25, 34.516, None),
        (617.0, 6.9, 1.85478),
        (-149.8, d10, None),  # 10
        (582.0, 6.62, 1.8515),
        (-128.15, d12, None),
        (76.35, 8.9, 1.6968),
        (-107.0, 1.754, None),
        (-148.15, 1.8, 1.80518),  # 15
        (54.3, 1.321, None),
        (71.3, 13.3, 1.437),
        (-44.7, 1.39, None),
        (-38.45, 1.9, 1.80518),
        (-107.9, 0.3, None),  # 20
        (0.0, 10.29, 1.48749),
        (-52.4, 46.211, None),
        (73.28, 9.0, 1.693),
        (1482.0, 69.527, None),
        (144.0, 7.28, 1.90366),  # 25
        (-1152.0, 70.507, None),
        (210.8, 2.6, 1.8061),
        (70.05, 5.613, None),
        (306.0, 8.92, 1.91082),
        (-90.9, 36.917, None),  # 30
        (-59.85, 4.97, 1.497),
        (-46.35, 55.021, None),
        (40.7, 9.04, 1.437),
        (-56.1, 2.213, None),
        (-52.85, 1.6, 1.78472),  # 35
        (43.45, 1.363, None),
        (47.65, 6.62, 1.53775),
        (-163.2, 26.652, None),
        (2532.0, 2.2, 1.497),
        (66.55, 0.88, None),  # 40
        (76.55, 10.4, 1.92286),
        (-96.35, 5.0, None),
        (0.0, 45.0, 1.51633),
        (0.0, 16.38, None),  # 44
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
out["f_rear"] = None  # this program cannot calculate it
print(json.dumps(out))
