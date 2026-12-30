"""Zoom lens, 9 elements, 6.6 to 31.85 mm, f/2.78 to 5.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d14, d16
    1: (1.08, 10.5, 2.8, 1.46),
    2: (4.28, 6.85, 3.84, 2.0),
    3: (7.25, 3.38, 4.94, 3.24),
    4: (8.78, 1.94, 8.01, 2.59),
    5: (9.51, 0.7, 12.64, 1.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.734, 3.81503e-05, 1.13065e-05, -4.06931e-07, 5.57665e-09),
    5: (0.0, -0.000822923, -1.09424e-05, 2.08584e-07, -5.80955e-08),
    9: (0.0, -0.0010411, -8.07966e-07, -4.43569e-06, 8.64254e-08),
    12: (0.0, 0.00469718, -8.50261e-06, -1.73554e-05, 4.19191e-06),
    13: (-2317.509, -0.000185235, -9.09826e-05, -0.000232982, 2.8628e-05),
    14: (0.0, 0.000523559, -0.000773655, -1.30728e-05, 9.3815e-06),
    16: (0.0, -0.000335014, 4.7416e-06, 4.18422e-07, -1.57103e-08),
}  # fmt: skip


def rows(d3, d7, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.105, 0.9, 1.84666),  # 1
        (13.55, 3.4, 1.497),
        (-65.008, d3, None),
        (-13.94, 1.0, 1.8061),
        (5.016, 1.25, None),  # 5
        (8.993, 1.8, 1.92286),
        (33.594, d7, None),
        (0.0, 0.0, None),
        (3.837, 2.64, 1.497),
        (197.151, 0.5, 1.6727),  # 10
        (5.421, 1.5, 1.58913),
        (-8.056, 1.75, None),
        (-45.923, 1.0, 1.6935),
        (4.948, d14, None),
        (10.719, 1.8, 1.48749),  # 15
        (-65.649, d16, None),
        (0.0, 0.53, 1.51633),
        (0.0, 0.6, None),  # 18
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
print(json.dumps(out))
