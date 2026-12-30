"""Zoom lens, 19 elements, 30.6 to 165.1 mm, f/4.6 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d24, d33, d35
    1: (0.467, 17.275, 4.505, 1.7, 40.176725),
    2: (17.796, 8.731, 1.969, 9.782, 44.818635),
    3: (41.243, 1.714, 1.36, 0.628, 62.52189),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    29: (0.0, -6.8521e-05, -1.0099e-07, -2.3092e-09, 1.1744e-10, -1.3601e-12),
}  # fmt: skip


def rows(d5, d15, d24, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (89.595, 1.53, 1.84666),  # 1
        (50.523, 6.97, 1.58913),
        (885.692, 0.127, None),
        (47.852, 5.695, 1.5168),
        (218.621, d5, None),  # 5
        (73.128, 1.02, 1.85),
        (14.317, 4.42, None),
        (-404.817, 2.55, 1.75),
        (-31.873, 1.02, 1.7725),
        (36.869, 1.105, None),  # 10
        (22.548, 2.635, 1.76182),
        (212.813, 1.53, None),
        (-45.353, 1.0, 1.7545),
        (38.34, 1.0, 1.80518),
        (171.51, d15, None),  # 15
        (0.0, 1.062, None),
        (33.59, 2.125, 1.5168),
        (145.888, 0.085, None),
        (28.299, 2.72, 1.51823),
        (-4683.183, 0.127, None),  # 20
        (40.246, 2.38, 1.5168),
        (-101.132, 2.125, None),
        (-26.751, 1.02, 1.84666),
        (397.583, d24, None),
        (43.689, 2.55, 1.51823),  # 25
        (-52.186, 0.127, None),
        (35.901, 2.89, 1.51823),
        (-32.031, 3.187, None),
        (-70.884, 0.03, 1.5179),
        (-58.398, 1.19, 1.85),  # 30
        (23.219, 1.02, None),
        (68.181, 2.55, 1.67339),
        (-66.682, d33, None),
        (-41.406, 1.598, 1.67),
        (-98.91, d35, None),  # 35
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
