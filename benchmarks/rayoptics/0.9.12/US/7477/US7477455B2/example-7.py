"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.34 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.41, 12.0, 2.67, 2.71),
    2: (5.31, 4.59, 7.62, 3.01),
    3: (13.44, 0.99, 8.82, 2.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.92762e-05, 2.7776e-08, -9.15888e-10, 5.47248e-12),
    5: (0.0, 0.000512256, -8.09209e-06, 5.44024e-08, -6.67324e-12),
    6: (0.0, 0.000191988, 2.22338e-05, -1.14828e-06, 1.57738e-08),
    12: (0.0, -0.000554571, 8.24357e-06, 6.09385e-06, 2.87293e-08),
    13: (0.0, 0.00150568, 4.5647e-05, 1.7779e-05, -7.2883e-07),
    17: (0.0, 1.37155e-05, 2.72491e-05, -1.36332e-06, 2.65001e-08),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (83.788, 0.8, 2.0017),  # 1
        (34.719, 0.1, None),
        (22.922, 3.35, 1.76802),
        (-51.39, d4, None),
        (-20.901, 0.79, 1.816),  # 5
        (10.215, 2.15, None),
        (63.089, 0.63, 1.883),
        (8.978, 0.91, None),
        (11.325, 2.43, 1.92286),
        (82.634, d10, None),  # 10
        (0.0, 0.1, None),
        (4.654, 2.7, 1.58913),
        (-15.636, 0.1, None),
        (5.506, 1.38, 1.58913),
        (18.812, 0.8, 2.00069),  # 15
        (3.248, d16, None),
        (17.62, 2.07, 1.7433),
        (-29.17, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
