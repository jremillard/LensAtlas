"""Zoom lens, 12 elements, 1 to 7.51 mm, f/1.6 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (0.1, 2.6, 0.67, 0.459357),
    2: (0.81, 1.9, 0.45, 0.6735303),
    3: (2.46, 0.25, 1.01, 0.09858564),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0325762, -0.010498, 0.0028759),
}  # fmt: skip


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (8.8399, 0.175, 1.80518),  # 1
        (3.4208, 0.6625, 1.62299),
        (-22.2667, 0.025, None),
        (2.7878, 0.4875, 1.6968),
        (7.4166, d5, None),  # 5
        (11.6424, 0.125, 1.7725),
        (1.0546, 0.36, None),
        (-3.2669, 0.1, 1.6968),
        (1.4918, 0.125, None),
        (1.7228, 0.3125, 1.84666),  # 10
        (9.0137, d11, None),
        (0.0, 0.1875, None),
        (1.9953, 0.6625, 1.58313),
        (-2.3549, 0.025, None),
        (-16.7755, 0.2875, 1.60311),  # 15
        (-5.2583, 0.072, None),
        (-2.5776, 0.1125, 1.69895),
        (10.749, d18, None),
        (2.9101, 0.3546, 1.48749),
        (-17.6118, 0.0188, None),  # 20
        (1.8604, 0.125, 1.84666),
        (1.21, 0.0615, None),
        (1.6192, 0.3255, 1.60311),
        (0.0, 0.75, None),
        (0.0, 0.7462, 1.51633),  # 25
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
