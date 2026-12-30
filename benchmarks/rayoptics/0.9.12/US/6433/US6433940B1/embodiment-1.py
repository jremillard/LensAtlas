"""Zoom lens, 11 elements, 39.319 to 164.382 mm, f/4.96 to 13.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d20
    1: (3.68833, 12.35471, 8.28699),
    2: (12.56033, 5.79428, 30.85166),
    3: (19.76177, 1.33706, 72.96047),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.125, 7.5359e-05, 2.0463e-07, 3.2548e-09, -2.9785e-10),
    14: (-5.1715, 3.2714e-05, 6.986e-08, -9.0299e-10, 1.3124e-11),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-36.1529, 1.2, 1.84666),  # 1
        (-54.4078, 0.2, None),
        (25.5545, 2.4215, 1.497),
        (-133.2312, d4, None),
        (0.0, 2.0, None),  # 5
        (-16.9867, 1.0, 1.7725),
        (8.7422, 3.3565, 1.69895),
        (-73.0473, 0.2, None),
        (29.0257, 3.124, 1.58913),
        (-19.3609, 0.7401, None),  # 10
        (-26.5554, 1.0, 1.80518),
        (26.5554, 3.6355, 1.6968),
        (-14.6956, d13, None),
        (-38.2626, 0.25, 1.5254),
        (-47.4401, 1.3, 1.7725),  # 15
        (47.4401, 0.1, None),
        (33.3286, 3.5615, 1.80518),
        (-194.2847, 4.5514, None),
        (-14.6422, 1.5, 1.6968),
        (-490.6813, d20, None),  # 20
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
