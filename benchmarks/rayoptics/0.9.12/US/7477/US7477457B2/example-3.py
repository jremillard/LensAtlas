"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.11 to 4.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.73, 10.93, 2.76, 2.84),
    2: (4.28, 3.71, 8.74, 3.04),
    3: (13.31, 0.72, 9.98, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000178466, -8.17272e-06, 2.01295e-07, -1.77746e-09),
    6: (0.0, 5.13913e-05, 2.24397e-05, -1.94651e-06, 5.11678e-08),
    10: (11.427, -0.000256902, -1.57604e-06, -1.15551e-07, 0.0),
    12: (0.0, -0.000939293, -5.83997e-06, -2.22901e-06, 3.45022e-07),
    13: (0.0, 0.000538804, 3.49744e-06, -2.93189e-06, 4.7455e-07),
    17: (0.0, 2.27544e-05, 1.04163e-05, -3.36814e-07, 5.32127e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (24.343, 0.8, 1.92286),  # 1
        (16.189, 0.16, None),
        (17.639, 3.05, 1.883),
        (598.304, d4, None),
        (-58.725, 0.82, 1.883),  # 5
        (6.041, 2.6, None),
        (407.018, 2.01, 2.0017),
        (-14.787, 0.08, None),
        (-13.762, 0.68, 1.83481),
        (-88.096, d10, None),  # 10
        (0.0, 0.1, None),
        (5.462, 2.7, 1.58913),
        (-11.013, 0.1, None),
        (5.53, 1.36, 1.59201),
        (13.426, 0.8, 2.00069),  # 15
        (3.443, d16, None),
        (19.462, 2.07, 1.7433),
        (-27.222, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.36, None),  # 22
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
