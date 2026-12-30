"""Zoom projection lens, 20.4 to 39.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d12, d14, d21
    1: (17.5669, 38.4099, 1.875, 7.9412, 0.9),
    2: (1.6, 0.6, 21.54, 0.9875, 41.9655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (9.28254, 2.69498e-06, 1.66465e-08, -9.32548e-11, 4.42842e-13, -7.57029e-16),
    4: (-4.03516, 6.46512e-06, -3.77153e-09, -1.85042e-10, 9.50324e-13, -2.21519e-15),
    20: (-27.97288, -1.59632e-05, -1.6179e-08, 5.12399e-11, -1.85141e-13, -3.94901e-16),
    21: (-5.91335, -1.44712e-05, -1.18896e-08, 3.18141e-11, -1.05013e-13, 2.27861e-16),
}  # fmt: skip


def rows(d7, d9, d12, d14, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (44.57786, 2.2, 1.84666),  # 1
        (19.26381, 6.985, None),
        (68.68298, 3.2, 1.52996),
        (31.402, 10.0059, None),
        (-23.06703, 2.0, 1.48749),  # 5
        (-142.42449, 4.5, 1.69895),
        (-42.55434, d7, None),
        (125.67028, 4.7452, 1.834),
        (-100.0108, d9, None),
        (49.52234, 4.4514, 1.58267),  # 10
        (445.16477, 19.4041, None),
        (0.0, d12, None),
        (-38.68609, 1.5, 1.7552),
        (-209.17028, d14, None),
        (-521.00866, 1.5, 1.834),  # 15
        (30.28309, 5.7, 1.48749),
        (-159.49708, 0.15, None),
        (54.58126, 8.4148, 1.48749),
        (-36.95692, 0.15, None),
        (-111.70304, 4.2005, 1.52996),  # 20
        (-55.88571, d21, None),
        (113.61568, 4.2, 1.48749),
        (-158.14288, 1.45, None),
        (0.0, 55.0, 1.84666),
        (0.0, 3.8, 1.51633),  # 25
        (0.0, 8.6125, None),  # 26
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
print(json.dumps(out))
