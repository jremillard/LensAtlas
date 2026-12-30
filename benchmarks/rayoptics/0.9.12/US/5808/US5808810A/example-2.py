"""Zoom lens, 6 elements, 5.15 to 14.935 mm, f/2.87 to 4.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d6, d7, d13, d18
    1: (1.3, 9.465, 7.293, 1.2, 4.208516),
    2: (7.332, 3.434, 5.161, 3.332, 4.208454),
    3: (9.565, 1.2, 1.2, 7.293, 4.20873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 4.5296e-05, 4.3909e-05, -7.9255e-07, -2.206e-07, 6.9472e-09),
    6: (0.0, -0.00066357, 3.5954e-05, -4.8206e-06, 3.8377e-08, -2.3361e-09),
    8: (0.0, -0.0004915, 1.6175e-06, -1.1428e-06, 6.3379e-08, -1.673e-09),
    13: (0.0, 0.00025135, 2.196e-05, -1.0696e-06, 1.1723e-09, 3.2604e-09),
}  # fmt: skip


def rows(d2, d6, d7, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (22.0131, 2.4, 1.48749),  # 1
        (76.8268, d2, None),
        (126.1705, 0.8, 1.60311),
        (4.0366, 2.23, None),
        (44.6457, 2.0, 1.80518),  # 5
        (-71.0142, d6, None),
        (0.0, d7, None),
        (5.8837, 3.2, 1.58913),
        (-718.6978, 0.15, None),
        (18.6867, 0.8, 1.84666),  # 10
        (6.4821, 0.74, None),
        (15.7129, 2.4, 1.713),
        (-16.5051, d13, None),
        (0.0, 3.2222, 1.51633),
        (0.0, 1.7778, 1.617),  # 15
        (0.0, 1.1111, None),
        (0.0, 0.8333, 1.51633),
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
