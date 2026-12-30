"""Zoom lens, 9 elements, 28.50 to 138.00 mm, f/4.8 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.8, 3.1, 11.63, 8.00428),
    2: (9.02, 2.8, 3.57, 38.921641),
    3: (14.7, 0.3, 3.48, 64.943667),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.322e-05, 3.9879e-07, -3.5918e-09),
    10: (0.0, 0.00016388, 1.0725e-06, -1.0973e-08),
    13: (0.0, 5.742e-05, 6.1735e-07, 1.0702e-08),
    14: (0.0, -4.6592e-05, 1.0334e-06, 6.0275e-09),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-28.382, 1.0, 1.84666),  # 1
        (-51.19, 0.1, None),
        (34.0, 3.0, 1.60311),
        (-50.661, d4, None),
        (-16.815, 1.0, 1.7725),  # 5
        (10.426, 2.86, 1.80518),
        (28.589, d7, None),
        (10.888, 1.0, 1.80518),
        (7.502, 3.7, 1.58913),
        (-108.815, 0.2, None),  # 10
        (43.46, 2.4, 1.51633),
        (-21.272, d12, None),
        (-113.135, 2.8, 1.58547),
        (-23.031, 3.16, None),
        (-9.678, 1.3, 1.72916),  # 15
        (768.406, d16, None),  # 16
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
