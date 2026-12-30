"""Zoom lens, 12 elements, 1 to 8 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21, d26
    1: (0.19, 3.7, 3.55, 0.74, 0.378069),
    2: (2.26, 1.41, 2.62, 1.89, 0.382269),
    3: (3.63, 0.26, 3.55, 0.74, 0.384813),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.253, -0.0001968, 0.0001898, 0.0001111, -9.399e-05),
    22: (0.1392, -3.106e-05, -0.0003892, 0.0001106, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (10.019, 0.277, 1.80518),  # 1
        (4.876, 1.259, 1.60311),
        (-39.08, 0.037, None),
        (4.79, 0.703, 1.6968),
        (15.516, d5, None),  # 5
        (12.553, 0.166, 1.883),
        (1.538, 0.635, None),
        (-2.51, 0.129, 1.6968),
        (2.733, 0.185, None),
        (3.114, 0.37, 1.84666),  # 10
        (-25.032, d11, None),
        (43.47, 0.129, 1.60311),
        (2.717, 0.74, None),
        (0.0, 0.277, None),
        (5.891, 0.648, 1.60342),  # 15
        (-5.939, d16, None),
        (10.288, 0.629, 1.51633),
        (-6.932, 0.027, None),
        (7.417, 0.166, 1.80518),
        (2.617, 1.111, 1.48749),  # 20
        (-6.833, d21, None),
        (3.163, 0.37, 1.58313),
        (4.993, 0.74, None),
        (0.0, 0.463, 1.51633),
        (0.0, 3.703, 1.60342),  # 25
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
