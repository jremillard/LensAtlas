"""Zoom lens, 7 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d11, d15
    1: (0.89, 7.72, 6.0, 40.7668),
    2: (18.275, 4.513, 3.5, 49.97471),
    3: (34.261, 3.001, 1.0, 57.48818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 1.8278e-08, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.2818e-05, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -6.8635e-06, -4.6873e-07, -9.9452e-10, 1.223e-11, 1.4053e-13),
    8: (0.0, 1.1462e-06, 1.0111e-08, 3.9871e-11, 1.1321e-13, 2.8142e-16),
    9: (0.0, 3.305e-05, 9.6637e-08, 7.1135e-10, 7.8628e-13, -4.1659e-14),
    10: (0.0, -2.7761e-05, -2.091e-07, -1.8536e-09, -4.4169e-12, 3.56e-14),
    12: (0.0, -3.1429e-05, -1.8195e-07, -8.647e-10, -9.5502e-12, -6.9719e-14),
    13: (0.0, 3.2433e-05, 5.3725e-08, -1.823e-09, -3.4886e-11, -2.9725e-13),
    14: (0.0, -4.6766e-05, -1.8834e-07, -4.8992e-09, -1.3229e-11, 7.833e-14),
}  # fmt: skip


def rows(d4, d10, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (52.658, 1.7, 1.84666),  # 1
        (37.78, 2.0, None),
        (38.283, 15.0, 1.671),
        (242.104, d4, None),
        (23.724, 2.5, 1.7725),  # 5
        (10.575, 7.0, None),
        (211.394, 2.0, 1.7725),
        (16.698, 1.52, None),
        (25.139, 2.0, 1.80518),
        (81.018, d10, None),  # 10
        (0.0, d11, None),
        (13.819, 8.0, 1.4931),
        (-19.659, 1.0, None),
        (39.526, 2.868, 1.84666),
        (20.319, d15, None),  # 15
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
