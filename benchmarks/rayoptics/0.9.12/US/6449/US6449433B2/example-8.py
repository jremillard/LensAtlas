"""Zoom lens, 15 elements, 7.5 to 71.5 mm, f/2.17 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d12, d22, d26, d30
    1: (1.0, 35.75, 1.0, 1.0, 2.031118),
    2: (45.3, 5.453, 3.838, 5.947, 2.052902),
    3: (49.091, 4.0, 2.749, 14.698, -1.698108),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -2.888e-05, -3.9221e-08, -5.8769e-10),
    20: (0.0, 0.0004418, 3.5794e-06, 9.3325e-08),
    26: (0.0, -7.3523e-05, -6.0792e-07, -5.955e-09),
}  # fmt: skip


def rows(d5, d12, d22, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (65.664, 1.2, 1.75518),  # 1
        (47.591, 5.244, 1.4931),
        (217.318, 0.1, None),
        (51.066, 4.398, 1.4931),
        (185.539, d5, None),  # 5
        (45.239, 0.8, 1.7545),
        (10.516, 7.57, None),
        (-40.143, 0.8, 1.80223),
        (23.63, 5.046, 1.79123),
        (-18.887, 0.656, None),  # 10
        (-15.69, 0.8, 1.84666),
        (-43.1, d12, None),
        (0.0, 0.8, None),
        (13.866, 2.194, 1.78923),
        (74.387, 5.348, None),  # 15
        (13.726, 3.113, 1.73284),
        (-13.373, 0.8, 1.84758),
        (8.964, 0.1, None),
        (7.206, 1.439, 1.5251),
        (14.351, 2.601, None),  # 20
        (21.969, 1.379, 1.7985),
        (-1723.989, d22, None),
        (342.635, 0.8, 1.66384),
        (8.966, 3.0, None),
        (24.255, 1.566, 1.7985),  # 25
        (120.635, d26, None),
        (25.459, 1.667, 1.7985),
        (884.189, 1.019, None),
        (0.0, 3.0, 1.5168),
        (0.0, d30, None),  # 30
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
