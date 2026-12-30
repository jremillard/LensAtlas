"""Zoom lens, 11 elements, 4.67 to 107.28 mm, f/3.45 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19, d21
    1: (0.3, 23.5, 2.15, 2.62, 6.84),
    2: (6.37, 13.06, 4.12, 4.73, 6.94),
    3: (16.38, 8.38, 6.45, 7.28, 4.89),
    4: (21.82, 3.41, 9.72, 11.8, 5.38),
    5: (30.94, 1.2, 6.43, 13.83, 4.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.29e-06, -1.03e-07, -1.45e-07, 0.0),
    9: (0.0, 1.47e-05, 1.08e-06, -5.23e-08, 0.0),
    13: (0.0, -0.000192, 5.35e-07, 7.65e-07, 0.0),
    14: (0.0, 0.000466, 1.11e-05, 4.23e-07, 6.66e-08),
    17: (0.0, -1.64e-05, -1.51e-07, -6.78e-07, 0.0),
    18: (0.0, 4.57e-06, -1.54e-05, 1.19e-06, 0.0),
    19: (0.0, -2.52e-05, -7.3e-06, -3.07e-07, 0.0),
    20: (0.0, 0.000102, 1.06e-05, -2.73e-11, 5.92e-11),
    21: (0.0, -6.63e-06, 1.18e-05, 2.57e-12, -2.3e-12),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (38.71, 0.9, 2.00069),  # 1
        (28.412, 3.0, 1.497),
        (-1812.198, 0.1, None),
        (27.281, 1.8, 1.59282),
        (68.974, d5, None),  # 5
        (31.9, 0.4, 1.883),
        (6.138, 3.83, None),
        (-11.729, 0.3, 1.7432),
        (31.039, 0.3, None),
        (16.533, 1.43, 1.94595),  # 10
        (0.0, d11, None),
        (0.0, 0.0, None),
        (6.078, 2.62, 1.58913),
        (277.137, 0.64, None),
        (14.569, 0.4, 1.91082),  # 15
        (4.451, 2.4, 1.51633),
        (-13.486, d17, None),
        (-50.602, 0.6, 1.5254),
        (7.176, d19, None),
        (18.439, 2.1, 1.497),  # 20
        (-22.666, d21, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 25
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
