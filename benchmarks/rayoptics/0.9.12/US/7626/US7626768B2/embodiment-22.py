"""Zoom lens, 7 elements, 7.39 to 21.06 mm, f/1.96 to 3.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (13.87, 7.7, 0.74, 0.509052),
    2: (5.97, 8.76, 3.31, 0.495852),
    3: (1.15, 10.79, 7.0, 0.50757),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000378966, -1.93884e-05, 5.84045e-07, -7.82448e-09, 4.56451e-11),
    2: (0.0, 0.000207611, -2.21333e-05, 2.23132e-07, 7.02082e-09, -1.59634e-10),
    7: (0.0, -0.000372392, -1.78195e-06, -1.22161e-08, -1.43045e-11, 0.0),
    8: (0.0, 0.000488425, -3.79645e-06, 9.63737e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (15.869, 0.72, 1.81474),  # 1
        (6.667, 3.18, None),
        (10.994, 1.78, 1.84666),
        (35.151, 1.59, None),
        (-11.86, 0.6, 1.72916),  # 5
        (-263.629, d6, None),
        (6.954, 2.52, 1.56907),
        (-18.119, 0.71, None),
        (11.113, 0.66, 1.92286),
        (6.443, 2.65, None),  # 10
        (-44.977, 1.3, 1.51823),
        (-8.568, d12, None),
        (-9.935, 0.6, 1.48749),
        (-30.569, d14, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
        (0.0, d18, None),  # 18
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
