"""Zoom lens, 17 elements, 6.01 to 104.91 mm, f/2.88 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d23, d27
    1: (1.0, 20.922, 3.691, 4.45),
    2: (22.821, 6.389, 6.824, 13.848),
    3: (42.652, 1.5, 23.722, 4.551),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -0.00015086371, -4.3013186e-06, 2.4186975e-07, -1.0426824e-08, 1.5727119e-10),
    22: (0.0, -2.3382801e-05, 4.4151149e-06, -9.8965393e-08, 0.0, 0.0),
    23: (0.0, 0.00018416651, 5.5132901e-06, -6.8891492e-08, 4.5219416e-11, 0.0),
    28: (0.0, 0.0010093154, -3.555382e-05, 1.2710906e-06, -5.8154686e-08, 0.0),
    29: (0.0, 0.0014841642, -4.3512515e-05, 1.103365e-06, -5.5064467e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (50.953, 1.8, 1.84666),  # 1
        (36.545, 0.01, 1.514),
        (36.545, 5.184, 1.497),
        (-421.145, 0.1, None),
        (42.19, 2.525, 1.62041),  # 5
        (74.796, d6, None),
        (23.801, 1.1, 1.883),
        (9.396, 4.963, None),
        (-148.533, 0.8, 1.67003),
        (7.727, 0.01, 1.514),  # 10
        (7.727, 3.384, 1.84666),
        (46.614, 2.508, None),
        (-10.799, 0.8, 1.72916),
        (-50.197, d14, None),
        (0.0, 2.0, None),  # 15
        (8.393, 3.256, 1.58913),
        (-47.186, 0.6, None),
        (89.88, 0.8, 1.8061),
        (9.296, 1.098, None),
        (11.264, 2.646, 1.497),  # 20
        (-37.064, 1.075, None),
        (253.863, 1.621, 1.53048),
        (221.963, d23, None),
        (18.159, 2.508, 1.497),
        (62.579, 0.01, 1.514),  # 25
        (62.579, 1.491, 1.67003),
        (44.935, d27, None),
        (-19.088, 1.787, 1.53048),
        (-14.198, 1.0, None),
        (0.0, 3.5, 1.51633),  # 30
        (0.0, 1.007, None),  # 31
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
