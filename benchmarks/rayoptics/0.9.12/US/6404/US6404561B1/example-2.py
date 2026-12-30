"""Zoom lens, 11 elements, 5.4 to 31 mm, f/2.91 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d11, d15, d21, d23
    1: (0.85, 15.836, 3.033, 3.65, 2.44055),
    2: (10.983, 6.454, 0.7, 6.938, 2.425504),
    3: (18.82, 1.5, 0.3, 8.58, 2.404317),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.00010832, -1.6138e-06, -1.8581e-07),
    11: (0.0, 9.5767e-05, -7.2129e-07, -2.0064e-07),
    18: (0.0, 0.00070719, -2.8509e-05, 8.5712e-08),
    19: (0.0, 0.0016595, -3.3283e-06, 5.2834e-07),
}  # fmt: skip


def rows(d5, d11, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (61.137, 1.1, 1.80518),  # 1
        (27.581, 5.0, 1.4931),
        (-105.275, 0.1, None),
        (20.146, 2.667, 1.781),
        (36.805, d5, None),  # 5
        (24.459, 0.75, 1.7545),
        (5.771, 3.683, None),
        (-13.089, 0.65, 1.618),
        (14.445, 0.5, None),
        (12.512, 2.455, 1.84506),  # 10
        (90.973, d11, None),
        (0.0, 1.0, None),
        (40.325, 2.093, 1.72916),
        (-9.013, 0.7, 1.85),
        (-39.711, d15, None),  # 15
        (6.951, 3.5, 1.58913),
        (65.236, 1.589, None),
        (1136.648, 1.709, 1.84506),
        (11.961, 1.2, None),
        (8.223, 2.65, 1.48749),  # 20
        (144.688, d21, None),
        (0.0, 3.0, 1.5168),
        (0.0, d23, None),  # 23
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
