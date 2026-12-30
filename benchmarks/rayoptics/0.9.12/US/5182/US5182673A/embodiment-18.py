"""Zoom lens, 8 elements, 36.499 to 101.996 mm, f/2.87 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (28.523, 7.274755),
    2: (11.184, 17.42505),
    3: (0.8, 34.41487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.876639, -1.35499e-05, -2.79592e-07, 9.6254e-10, -1.73627e-11),
    15: (-0.83181, -1.30114e-05, -1.11523e-08, -2.80004e-10, -7.01864e-14),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-89.691, 0.8, 1.883),  # 1
        (30.634, 1.138, None),
        (32.793, 4.196, 1.80518),
        (274.523, d4, None),
        (16.964, 10.565, 1.497),  # 5
        (-26.742, 0.8, 1.883),
        (-42.109, 0.8, None),
        (0.0, 0.8, None),
        (25.025, 3.458, 1.50378),
        (-28.988, 0.8, 1.883),  # 10
        (51.825, 7.049, None),
        (0.0, 14.911, None),
        (-289.068, 2.44, 1.84666),
        (-51.411, 5.86, None),
        (-11.477, 0.8, 1.497),  # 15
        (-68.109, d16, None),  # 16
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
