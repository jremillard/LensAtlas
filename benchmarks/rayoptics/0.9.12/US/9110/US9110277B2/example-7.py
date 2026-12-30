"""Projection zoom lens, 11 elements, 15.83 to 25.4 mm, f/1.56 to 1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.78  # no value depends on it

POSITIONS = {  # d2, d8, d10, d13, d20
    1: (5.45, 21.58, 11.7, 1.97, 1.1),
    2: (7.38, 7.66, 11.42, 2.87, 12.03),
    3: (4.8, 1.0, 10.65, 4.0, 20.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.3379, -1.1365e-06, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.6397e-05, -1.4618e-08, 2.6093e-12, -3.63e-14, -2.91e-17),
    8: (-5.6842, 2.4757e-06, 1.2638e-09, 1.4347e-11, 0.0, 0.0),
    18: (0.0, 2.9735e-05, 1.4967e-08, 4.2471e-11, -6.3983e-13, 0.0),
}  # fmt: skip


def rows(d2, d8, d10, d13, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (80.275, 2.0, 1.65844),  # 1
        (23.14, d2, None),
        (36.69, 3.0, 1.53116),
        (22.058, 17.17, None),
        (-25.566, 2.0, 1.6968),  # 5
        (-42.483, 0.1, None),
        (185.266, 3.5, 1.60737),
        (-98.247, d8, None),
        (28.585, 5.0, 1.65844),
        (-376.982, d10, None),  # 10
        (0.0, 0.0, None),
        (27.92, 3.8, 1.72342),
        (111.207, d13, None),
        (-72.062, 1.5, 1.80518),
        (36.401, 3.58, None),  # 15
        (-17.819, 2.0, 1.64769),
        (24.528, 4.8, 1.58642),
        (-78.564, 0.1, None),
        (83.865, 6.4, 1.58913),
        (-20.946, d20, None),  # 20
        (37.168, 5.2, 1.51633),
        (-135.89, 5.75, None),
        (0.0, 25.75, 1.51633),
        (0.0, 3.0, None),  # 24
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
