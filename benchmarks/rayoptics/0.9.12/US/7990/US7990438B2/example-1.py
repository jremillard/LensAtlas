"""Zoom lens, 8 elements, 6.53 to 31.35 mm, f/3.48 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d13, d15
    1: (0.83, 7.76, 3.33, 3.57),
    2: (4.62, 4.82, 8.67, 3.05),
    3: (9.44, 1.68, 9.94, 2.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 4.12725e-05, 6.93194e-08, -5.03992e-09, 4.54452e-11, 0.0, 0.0, 0.0),
    4: (0.232, 0.000306592, 2.98441e-05, -1.5286e-06, 2.61101e-08, 0.0, 0.0, 0.0),
    5: (-0.394, -0.00038232, 7.70476e-05, -2.22263e-06, 6.93214e-08, 0.0, 0.0, 0.0),
    9: (-0.234, -0.000941013, 4.11176e-05, 4.33798e-06, 1.94113e-06, 0.0, 0.0, 0.0),
    10: (0.0, 0.00153267, 3.70795e-05, 2.25354e-06, 4.16624e-06, 0.0, 0.0, 0.0),
    14: (-187.333, 0.00110703, -7.60484e-05, 4.34536e-06, -8.93179e-08, 1.7531e-11, -1.6458e-10, 7.61748e-12),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (13.941, 0.8, 1.92286),  # 1
        (10.26, 3.33, 1.58233),
        (-45.37, d3, None),
        (-13.175, 0.9, 1.83481),
        (4.18, 0.8, None),  # 5
        (5.674, 2.07, 1.94595),
        (9.459, d7, None),
        (0.0, 0.0, None),
        (4.39, 1.6, 1.51573),
        (-10.248, 0.1, None),  # 10
        (7.016, 2.0, 1.7725),
        (-4.424, 0.4, 1.7495),
        (3.071, d13, None),
        (27.505, 1.87, 1.7433),
        (-21.289, d15, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.36, None),  # 19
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
