"""Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d18
    1: (0.89, 13.375, 3.415, 35.575039),
    2: (18.88, 7.188, 10.602, 35.573825),
    3: (35.822, 3.0, 15.79, 35.572069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.3949e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -5.808e-06, -4.787e-07, -1.3509e-09, 2.474e-11, 1.9251e-13),
    10: (0.0, 3.4334e-05, 1.0817e-07, 5.7438e-10, -1.69516e-12, 2.6774e-13),
    11: (0.0, -2.6294e-05, -2.2057e-07, -1.7526e-09, 1.8059e-12, 1.9316e-13),
    13: (0.0, -3.1987e-05, -1.7876e-07, -1.075e-10, -1.075e-11, -7.9336e-14),
    14: (0.0, 3.2418e-05, 6.419e-08, -1.7002e-09, -3.3892e-11, -2.9127e-13),
    15: (0.0, -4.4937e-05, -2.0549e-07, -4.9906e-09, -1.3284e-11, 8.1384e-14),
    17: (0.0, -2.2832e-07, -3.7973e-09, 1.2261e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (75.298, 1.7, 1.84666),  # 1
        (51.0, 7.7, 1.67),
        (416.63, 0.1, None),
        (36.191, 4.0, 1.7725),
        (39.138, d5, None),  # 5
        (24.723, 2.5, 1.7725),
        (10.318, 7.0, None),
        (344.188, 2.0, 1.7725),
        (20.88, 1.5, None),
        (35.553, 2.0, 1.80518),  # 10
        (164.904, d11, None),
        (0.0, 1.0, None),
        (13.625, 8.0, 1.4931),
        (-20.689, 1.0, None),
        (26.846, 2.868, 1.84666),  # 15
        (16.899, d16, None),
        (18491.12, 2.0, 1.7725),
        (153.213, d18, None),  # 18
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
