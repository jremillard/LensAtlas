"""Zoom lens, 16 elements, 28.8 to 194.04 mm, f/3.42 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30
    1: (2.05, 20.59, 6.3, 39.087804),
    2: (19.66, 10.93, 2.69, 61.393164),
    3: (38.66, 1.8, 1.12, 80.45831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.5569e-06, 6.5972e-09, -3.0515e-11, 2.3865e-13),
    22: (0.0, -1.9378e-05, 3.2953e-09, -1.6278e-12, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (110.1202, 2.0, 1.80458),  # 1
        (45.3047, 7.9, 1.65844),
        (292.339, 0.1, None),
        (56.1115, 5.1, 1.7335),
        (302.527, d5, None),  # 5
        (101.7605, 1.5, 1.84042),
        (17.2357, 5.5, None),
        (-46.3899, 1.2, 1.79668),
        (76.8704, 0.1, None),
        (31.7453, 4.6, 1.74077),  # 10
        (-39.1956, 1.0, None),
        (-22.6074, 1.2, 1.79668),
        (36.4138, 2.5, 1.86074),
        (488.1784, d14, None),
        (0.0, 0.7, None),  # 15
        (32.1384, 3.5, 1.65844),
        (-88.1565, 0.1, None),
        (46.5535, 2.8, 1.65844),
        (-259.3912, 1.25, None),
        (-37.5471, 1.2, 1.86074),  # 20
        (461.1561, d21, None),
        (32.5992, 4.6, 1.51835),
        (-35.5563, 2.5, None),
        (80.31, 1.5, 1.80384),
        (23.2292, 1.9, None),  # 25
        (174.5852, 2.8, 1.66755),
        (-51.0425, 0.1, None),
        (62.1005, 6.1, 1.57501),
        (-17.0, 1.2, 1.79668),
        (105.4175, d30, None),  # 30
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
