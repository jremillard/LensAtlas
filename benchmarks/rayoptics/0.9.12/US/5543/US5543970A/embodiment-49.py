"""Zoom lens, 8 elements, 37.9 to 6.7 mm, f/1.94 to 2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d18
    1: (17.104, 1.0, 3.5, 1.0, 1.456469),
    2: (9.656, 8.447, 1.863, 2.637, 1.459128),
    3: (1.0, 17.104, 2.072, 2.428, 1.457859),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.9057e-06, 1.1251e-08, -8.7377e-10, 7.4229e-12, -3.0645e-14),
    8: (0.0, -0.00032563, -1.9605e-06, -4.145e-08, -6.3958e-09, -4.2775e-11),
    11: (0.0, 0.00039421, 1.2645e-06, -2.066e-07, 3.3031e-08, -1.0466e-09),
    14: (0.0, 0.00028947, -9.4543e-07, 3.9259e-07, -5.902e-08, 1.9613e-09),
}  # fmt: skip


def rows(d4, d8, d9, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.523, 1.1, 1.8335),  # 1
        (13.136, 0.8, None),
        (14.089, 5.8, 1.6968),
        (221.028, d4, None),
        (-102.927, 0.9, 1.7725),  # 5
        (5.611, 2.6, None),
        (93.696, 2.5, 1.8335),
        (-44.358, d8, None),
        (0.0, d9, None),
        (13.64, 2.5, 1.713),  # 10
        (-62.699, 2.0, None),
        (78.902, 0.9, 1.84666),
        (9.098, 3.6, 1.7545),
        (-8.982, d14, None),
        (100.0, 0.9, 1.7725),  # 15
        (8.771, 2.0, None),
        (0.0, 5.5, 1.5168),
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
print(json.dumps(out))
