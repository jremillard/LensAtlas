"""Zoom lens, 14 elements, 5.15 to 102.29 mm, f/2.86 to 4.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d22, d25
    1: (0.8, 37.57, 7.02, 7.97),
    2: (32.05, 3.25, 10.12, 20.88),
    3: (45.84, 1.93, 25.61, 7.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0200153, -6.6214e-05, -4.2885e-07, -6.53275e-10, -1.50356e-10),
    23: (-0.449227, -1.50742e-06, -4.08979e-08, 2.08326e-08, -4.58824e-10),
}  # fmt: skip


def rows(d6, d14, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (68.716, 1.85, 2.106),  # 1
        (47.945, 5.6, 1.48749),
        (-1077.959, 0.1, None),
        (41.838, 1.53, 1.89),
        (46.404, 3.5, 1.6968),  # 5
        (100.111, d6, None),
        (54.779, 1.05, 1.883),
        (9.394, 3.47, None),
        (86.358, 1.05, 1.883),
        (16.999, 2.7, None),  # 10
        (-55.952, 0.8, 1.7725),
        (107.507, 0.1, None),
        (21.075, 2.3, 1.92286),
        (243.507, d14, None),
        (0.0, 0.55, None),  # 15
        (9.97, 3.14, 1.8061),
        (48.526, 1.0, None),
        (15.186, 1.05, 1.84666),
        (9.515, 0.8, None),
        (17.42, 0.5, 2.0033),  # 20
        (6.258, 2.71, 1.65844),
        (-151.147, d22, None),
        (27.585, 2.0, 1.6779),
        (-31.81, 0.6, 1.69895),
        (-137.046, d25, None),  # 25
        (0.0, 0.75, 1.51633),
        (0.0, 0.5, None),  # 27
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
