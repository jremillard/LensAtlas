"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.08 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.74, 11.11, 2.72, 2.6),
    2: (0.99, 3.28, 9.93, 2.99),
    3: (13.33, 0.91, 10.06, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -8.01634e-06, 1.74636e-05, -9.27328e-07, 8.36328e-09),
    10: (335.081, -0.000297735, 3.50224e-06, -1.54842e-07, 0.0),
    12: (0.0, -0.000917134, 1.14404e-05, -5.40338e-06, 5.59156e-07),
    13: (0.0, 0.000420917, 2.06348e-05, -7.89133e-06, 8.16743e-07),
    17: (0.0, 4.79555e-05, 7.02757e-06, -2.32832e-07, 3.8742e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (21.541, 0.81, 1.94595),  # 1
        (15.611, 0.24, None),
        (15.754, 3.0, 1.83481),
        (86.752, d4, None),
        (689.472, 0.82, 1.883),  # 5
        (5.858, 2.64, None),
        (187.16, 1.74, 2.10227),
        (-20.892, 0.11, None),
        (-17.292, 0.8, 1.883),
        (-218.644, d10, None),  # 10
        (0.0, 0.1, None),
        (5.786, 2.7, 1.58913),
        (-10.671, 0.1, None),
        (5.093, 1.45, 1.59201),
        (13.011, 0.8, 2.00069),  # 15
        (3.389, d16, None),
        (26.835, 2.07, 1.7433),
        (-20.472, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.35, None),  # 22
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
