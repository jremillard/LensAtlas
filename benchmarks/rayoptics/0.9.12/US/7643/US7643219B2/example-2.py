"""Zoom lens, 9 elements, 5.1 to 49.1 mm, f/3.38 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d3, d8, d13, d16
    1: (0.3, 11.25, 3.42, 6.14),
    2: (4.45, 7.78, 4.11, 7.22),
    3: (9.47, 4.56, 13.82, 7.0),
    4: (13.73, 3.69, 16.4, 5.7),
    5: (18.1, 1.34, 18.37, 3.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.98648e-05, -2.06809e-08, 0.0, 0.0),
    4: (0.0, 0.00119346, -4.90496e-05, 9.8216e-07, -8.23181e-09),
    5: (0.0, 0.00122557, 3.60513e-05, -2.55133e-06, -1.82267e-08),
    8: (0.0, -0.000535762, -1.58676e-05, 4.60963e-07, -4.90426e-09),
    10: (0.0, -0.00128368, -2.82048e-05, -3.78597e-06, -7.30725e-08),
    11: (0.0, 0.000933519, -6.37821e-05, 2.56978e-06, -2.74414e-08),
    13: (0.0, -2.32547e-05, 8.05407e-05, 0.0, 0.0),
    17: (0.009, -4.23673e-07, 4.42225e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (17.384, 0.8, 1.94595),  # 1
        (15.2, 3.85, 1.497),
        (-87.716, d3, None),
        (-23.736, 0.8, 1.83481),
        (5.792, 1.77, None),  # 5
        (68.588, 1.6, 1.94595),
        (-14.185, 0.6, 1.7725),
        (85.921, d8, None),
        (0.0, 0.3, None),
        (4.18, 2.35, 1.497),  # 10
        (-14.786, 0.1, None),
        (5.675, 0.7, 2.0017),
        (3.607, d13, None),
        (37.999, 1.6, 1.7432),
        (-19.254, 0.0, None),  # 15
        (0.0, d16, None),
        (-55.02, 0.4, 1.52542),
        (-59.976, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 20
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
