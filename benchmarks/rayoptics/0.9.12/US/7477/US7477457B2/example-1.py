"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.1 to 4.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.73, 10.82, 2.75, 2.83),
    2: (4.49, 3.67, 8.58, 3.05),
    3: (13.26, 0.68, 9.99, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000199104, -8.59909e-06, 2.01071e-07, -1.73584e-09),
    6: (0.0, 7.61962e-05, 2.30339e-05, -1.98717e-06, 4.99512e-08),
    10: (10.849, -0.000264668, -1.16671e-06, -1.29451e-07, 0.0),
    12: (0.0, -0.000920803, 7.90503e-06, -4.58612e-06, 5.46733e-07),
    13: (0.0, 0.000531169, 2.85804e-05, -8.58478e-06, 9.90563e-07),
    17: (0.0, -2.0664e-06, 1.19043e-05, -4.13589e-07, 6.77582e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (19.996, 0.8, 1.92286),  # 1
        (15.394, 0.26, None),
        (17.278, 3.11, 1.76802),
        (534.344, d4, None),
        (-58.703, 0.82, 1.883),  # 5
        (5.969, 2.65, None),
        (-431.058, 1.95, 2.0017),
        (-14.597, 0.07, None),
        (-13.708, 0.67, 1.816),
        (-67.948, d10, None),  # 10
        (0.0, 0.1, None),
        (5.491, 2.7, 1.58913),
        (-11.075, 0.1, None),
        (5.503, 1.38, 1.59201),
        (13.913, 0.8, 2.00069),  # 15
        (3.463, d16, None),
        (19.919, 2.07, 1.7433),
        (-25.922, d18, None),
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
