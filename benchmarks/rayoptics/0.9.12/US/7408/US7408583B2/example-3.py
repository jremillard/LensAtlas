"""Zoom lens, 11 elements, 4.7 to 18.33 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d11, d20, d26
    1: (6.292, 13.325, 0.5, 1.166, 1.187847),
    2: (2.96, 5.877, 6.977, 5.469, 1.185918),
    3: (1.3, 0.7, 2.315, 16.967, 1.179031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.0017397967, -9.1160979e-05, 2.9224094e-06, -4.0584567e-08),
    6: (0.0, 0.0016445071, -8.8694544e-05, 2.74702e-06, -3.6829935e-08),
    19: (0.0, -0.0010051789, -4.3416227e-05, -9.4308727e-07, 0.0),
    21: (0.0, -0.0011122267, 6.9843781e-05, -5.6596129e-06, 1.6600757e-08),
    22: (0.0, 0.0010462187, 1.6953135e-05, -1.3778696e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (30.875, 0.954, 1.85),  # 1
        (9.153, 2.354, None),
        (0.0, 10.1, 1.84666),
        (0.0, d4, None),
        (-15.727, 1.1, 1.522),  # 5
        (12.473, 0.918, None),
        (12.002, 1.5, 1.80518),
        (94.922, d8, None),
        (84.102, 1.948, 1.691),
        (-9.398, 0.8, 1.84666),  # 10
        (-18.254, d11, None),
        (0.0, 0.722, None),
        (6.914, 2.634, 1.67),
        (-178.846, 0.5, None),
        (-110.237, 3.6, 1.713),  # 15
        (-6.743, 0.01, 1.514),
        (-6.743, 1.0, 1.834),
        (7.808, 0.897, None),
        (10.638, 1.818, 1.84506),
        (8.447, d20, None),  # 20
        (-16.174, 2.116, 1.522),
        (-5.13, 0.6, None),
        (0.0, 1.667, 1.5168),
        (0.0, 0.556, None),
        (0.0, 0.833, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
