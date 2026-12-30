"""Zoom lens, 12 elements, 6.45 to 49.02 mm, f/3.57 to 5.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d12, d17, d22, d25
    1: (0.6, 11.01, 16.12, 3.87, 10.45),
    2: (7.23, 4.38, 8.76, 11.84, 9.75),
    3: (11.11, 0.5, 0.5, 26.91, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.59778e-05, -6.40827e-08, 1.37084e-10, 2.21666e-13),
    10: (0.0, -0.000413584, -2.54841e-06, -3.58568e-08, -8.87672e-10),
    18: (0.0, -0.000140758, 4.31176e-06, -2.62736e-07, 6.18635e-09),
    19: (0.0, 0.000121974, 5.77621e-06, -3.587e-07, 8.62355e-09),
    25: (0.0, 0.000108737, -3.40246e-06, 2.93721e-07, -8.94187e-09),
}  # fmt: skip


def rows(d8, d12, d17, d22, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (-334.712, 1.25, 1.92286),  # 1
        (25.04, 1.67, None),
        (0.0, 17.0, 1.801),
        (0.0, 0.2, None),
        (45.567, 1.93, 1.6968),  # 5
        (-159.676, 0.2, None),
        (20.345, 3.17, 1.6935),
        (-69.44, d8, None),
        (-38.592, 1.0, 1.8061),
        (7.322, 0.99, None),  # 10
        (17.008, 1.25, 1.92286),
        (29.148, d12, None),
        (21.63, 1.89, 1.92286),
        (-70.785, 0.5, None),
        (0.0, 0.89, None),  # 15
        (-22.691, 0.69, 1.8061),
        (55.271, d17, None),
        (10.316, 4.16, 1.497),
        (-15.372, 0.2, None),
        (27.419, 3.35, 1.6968),  # 20
        (-12.324, 0.68, 1.801),
        (14.345, d22, None),
        (60.838, 0.63, 1.801),
        (8.388, 3.68, 1.58913),
        (-19.868, d25, None),  # 25
        (0.0, 0.75, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.31, None),  # 29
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
