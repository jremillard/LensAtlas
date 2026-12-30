"""Zoom lens, 11 elements, 5.853 to 17.56 mm, f/3.21 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d9, d13, d18, d20, d24
    1: (7.187, 0.618, 7.549, 2.209, 1.742, 0.504433),
    2: (4.121, 3.684, 4.484, 1.603, 5.413, 0.507515),
    3: (0.554, 7.251, 0.917, 2.516, 8.067, 0.504152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000342823, -1.01728e-05, 2.39218e-07, -9.02508e-09),
    19: (0.0, -7.06319e-05, 2.69369e-06, -2.29866e-07, 0.0),
    20: (0.0, -4.70796e-05, 2.01628e-06, -3.85764e-07, 0.0),
    21: (0.0, -0.000118709, 9.4972e-07, -4.80307e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d13, d18, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (36.658, 0.7, 1.7725),  # 1
        (6.475, 2.422, None),
        (0.0, 6.5, 1.84666),
        (0.0, d4, None),
        (0.0, 1.01, 1.58913),  # 5
        (-20.965, 0.1, None),
        (11.576, 1.676, 1.7859),
        (-22.204, 0.6, 1.84666),
        (-162.342, d9, None),
        (-19.565, 1.199, 1.84666),  # 10
        (-5.268, 0.6, 1.883),
        (18.45, 0.402, None),
        (0.0, d13, None),
        (22.468, 2.0, 1.58913),
        (-10.66, 0.1, None),  # 15
        (12.349, 2.581, 1.497),
        (-8.786, 0.6, 1.84666),
        (-33.96, d18, None),
        (-22.681, 0.85, 1.6028),
        (11.213, d20, None),  # 20
        (8.692, 1.986, 1.6028),
        (53.704, 5.768, None),
        (0.0, 1.1, 1.5168),
        (0.0, d24, None),  # 24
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
