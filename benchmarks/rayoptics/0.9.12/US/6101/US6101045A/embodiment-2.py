"""Zoom lens, 8 elements, 39.35 to 86.63 mm, f/3.56 to 7.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (11.131, 5.976588),
    2: (5.678, 21.90368),
    3: (2.04, 45.299533),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -4.0802208e-05, -2.3185547e-07, 2.1236418e-09, -5.1349555e-11, -5.2008093e-13),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (19.696, 3.2, 1.54072),  # 1
        (-5523.946, 0.7, None),
        (-37.888, 2.36, 1.834),
        (44.635, 3.79, None),
        (-104.751, 1.7, 1.584),  # 5
        (-124.708, 2.24, None),
        (42.602, 3.65, 1.4931),
        (-18.189, 1.2, None),
        (0.0, 1.0, None),
        (44.912, 1.0, 1.5168),  # 10
        (170.569, d11, None),
        (-31.515, 2.7, 1.70055),
        (-18.608, 3.81, None),
        (-17.762, 1.5, 1.805),
        (-118.068, 3.7, None),  # 15
        (-14.87, 1.8, 1.717),
        (-28.071, d17, None),  # 17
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
