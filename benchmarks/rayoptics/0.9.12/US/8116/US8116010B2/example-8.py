"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.935, 0.114, 0.806, -0.01061673),
    2: (0.829, 0.212, 0.814, -0.01145685),
    3: (0.755, 0.264, 0.837, -0.0132469),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-90.99797, -0.180629, 1.69655, -2.20737, 1.11705, 0.136356, 0.921774, -1.26542, 0.882081, -4.69278, 3.76442, 14.5585, -40.3441, 44.2576, -18.4183),
    2: (-90.96561, -0.12204, 1.33839, 0.962683, -6.9145, 6.53054, 5.57412, -1.63486, -8.81709, 0.949415, -36.5107, 36.8136, -4.06788, 160.775, -178.388),
    8: (0.0, 0.0, -0.267806, 0.0, -1.59101, 0.0, 5.60364, 0.0, -26.7409, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -0.161891, 0.0, -1.01552, 0.0, 2.12085, 0.0, -10.8753, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-20.915, 0.209, 1.491),  # 1
        (4.216, 0.293, None),
        (-3.868, 0.065, 1.4875),
        (0.976, d4, None),
        (2.092, 0.168, 1.7725),  # 5
        (-5.556, 0.209, None),
        (0.0, 1.209, None),
        (-7.685, 0.262, 1.5686),
        (-1.148, d9, None),
        (-1.191, 0.06, 1.7552),  # 10
        (2.626, 0.166, None),
        (-23.674, 0.267, 1.5891),
        (-1.298, 0.005, None),
        (1.948, 0.325, 1.6204),
        (-3.471, d15, None),  # 15
        (0.0, 1.27, 1.5163),
        (0.0, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
