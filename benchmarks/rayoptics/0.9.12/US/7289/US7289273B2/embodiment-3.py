"""Zoom lens, 6 elements, 3.23138 to 8.45392 mm, f/2.8455 to 4.9351. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.16  # no value depends on it

POSITIONS = {  # d3, d8, d13, d14
    1: (4.59091, 0.54016, 0.51571, -0.000123),
    2: (2.31694, 2.04018, 0.49149, -0.001995),
    3: (0.62178, 4.81213, 0.51551, 0.00152),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.011328, 0.001524, -8.1836e-05),
    2: (0.0, -0.02, 0.0018548, -0.00011687),
    3: (0.0, -0.01621, 0.0045973, -0.00039298),
    5: (-3.6735, 0.015546, -0.0016898, 0.0),
    6: (0.0, 0.0088169, 0.00078395, -0.00047145),
    8: (3.2912, -0.010175, 0.0021986, -0.0010915),
    10: (0.0, -0.008, 0.0, 0.0),
    11: (-1.8636, 0.0016784, 0.00021725, -3.6642e-05),
}  # fmt: skip


def rows(d3, d8, d13, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-66.0069, 0.4, 1.60687),  # 1
        (1996.5066, 0.9, 1.52542),
        (4.0125, d3, None),
        (0.0, 0.6563, None),
        (2.5696, 1.3432, 1.52542),  # 5
        (-3.4415, 0.9845, None),
        (-8.1032, 1.2113, 1.60687),
        (3.3418, d8, None),
        (15.8235, 0.1, 1.60687),
        (6.9465, 1.1972, 1.52542),  # 10
        (-3.809, 0.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, d13, None),
        (0.0, d14, None),  # 14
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
