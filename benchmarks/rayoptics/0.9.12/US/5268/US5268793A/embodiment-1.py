"""Zoom lens, 7 elements, 40.1 to 5.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d18
    1: (23.066, 1.4, 6.5, 1.7, 1.285421),
    2: (18.23, 6.236, 2.966, 5.234, 1.285127),
    3: (1.201, 23.265, 4.423, 3.777, 1.286177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00033018, 5.978e-06, -1.3526e-07, 9.4977e-09),
    10: (0.0, -5.9883e-05, -4.2068e-07, 1.9791e-08, -4.8787e-10),
    14: (0.0, 0.00019506, 2.6452e-06, -6.0299e-08, 2.4435e-09),
}  # fmt: skip


def rows(d4, d8, d9, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (23.091, 1.2, 1.8335),  # 1
        (15.354, 1.0, None),
        (16.607, 3.6, 1.7725),
        (390.485, d4, None),
        (-47.413, 1.0, 1.7725),  # 5
        (5.909, 2.4, None),
        (26.775, 1.9, 1.84506),
        (3820.877, d8, None),
        (0.0, d9, None),
        (10.443, 3.2, 1.7725),  # 10
        (29.467, 3.6, None),
        (27.088, 1.1, 1.8335),
        (8.329, 3.2, 1.7725),
        (-38.441, d14, None),
        (0.0, 4.84, 1.5168),  # 15
        (0.0, 2.6, None),
        (0.0, 0.59, 1.5168),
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
