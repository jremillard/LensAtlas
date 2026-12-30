"""Zoom lens, 8 elements, 5.6 to 14.75 mm, f/2.8 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d6, d7, d14, d18
    1: (11.379, 10.246, 0.2, 2.57989e-05),
    2: (8.038, 9.218, 1.228, 0.0003696243),
    3: (5.862, 8.19, 2.255, 0.001136597),
    4: (4.439, 7.163, 3.282, 0.001465083),
    5: (2.991, 5.108, 5.338, 0.001050018),
    6: (2.991, 0.998, 9.448, 0.002332709),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 6.085e-05, 4.954e-07, 9.721e-09),
    13: (0.0, -0.0007024, -8.844e-06, -3.487e-07),
}  # fmt: skip


def rows(d6, d7, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (12.356, 1.3, 1.6691),  # 1
        (6.25, 4.622, None),
        (-70.102, 1.1, 1.72),
        (12.351, 1.328, None),
        (11.946, 2.2, 1.80518),  # 5
        (34.386, d6, None),
        (0.0, d7, None),
        (8.937, 2.341, 1.58913),
        (109.84, 0.582, None),
        (9.247, 3.0, 1.48749),  # 10
        (-26.849, 1.2, 1.80518),
        (14.316, 1.635, None),
        (19.132, 2.0, 1.6691),
        (62.488, d14, None),
        (15.87, 2.5, 1.74077),  # 15
        (16.617, 4.001, None),
        (0.0, 5.0, 1.51633),
        (0.0, d18, None),  # 18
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
print(json.dumps(out))
