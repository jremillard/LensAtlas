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
    1: (1.95, 8.704, 7.82, 1.2, 4.364349),
    2: (7.698, 2.956, 5.531, 3.49, 4.363796),
    3: (9.454, 1.2, 1.2, 7.82, 4.364681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00063564, -1.9176e-05, -1.0436e-06, 7.1398e-08, -5.1862e-09),
    8: (0.0, -0.0004547, -8.2785e-06, -6.2444e-07, 7.6006e-08, -2.628e-09),
    12: (0.0, -0.00025873, -1.7026e-05, 2.2742e-06, -1.9309e-07, 3.2543e-09),
}  # fmt: skip


def rows(d2, d6, d7, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (37.0217, 2.2, 1.48749),  # 1
        (-156.1195, d2, None),
        (-89.3465, 0.8, 1.60311),
        (4.1868, 1.85, None),
        (39.7462, 2.3, 1.80518),  # 5
        (-63.5644, d6, None),
        (0.0, d7, None),
        (5.9306, 3.4, 1.58913),
        (-112.8018, 0.15, None),
        (18.5867, 0.8, 1.84666),  # 10
        (6.3746, 1.0, None),
        (19.2246, 2.3, 1.713),
        (-14.3982, d13, None),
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
