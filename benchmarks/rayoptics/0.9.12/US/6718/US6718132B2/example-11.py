"""Zoom lens, 15 elements, 7.406 to 34.806 mm, f/2.79 to 4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d12, d16, d23, d25
    1: (1.0, 11.59, 6.594, 3.589, 2.113),
    2: (6.514, 6.075, 2.908, 6.538, 2.662),
    3: (11.61, 1.0, 1.0, 9.555, 1.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.3384, -8.16702e-06, -6.83542e-08, 5.0119e-10, -2.99601e-12),
    7: (0.0, 0.000135267, -2.9502e-06, 6.64739e-08, -7.9286e-10),
    14: (-3.13741, 0.00010301, -1.7393e-06, -6.7796e-08, 6.72154e-09),
    17: (-1.23838, -2.90971e-05, 1.99782e-06, -7.63156e-08, 8.21115e-10),
    20: (-7.69343, 0.000134716, -1.1139e-06, -4.77502e-08, 7.36021e-10),
    24: (-0.15276, 7.48987e-05, 5.45133e-06, -2.92926e-07, 5.07897e-09),
}  # fmt: skip


def rows(d6, d12, d16, d23, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (39.039, 1.2, 1.84666),  # 1
        (19.608, 2.186, 1.62041),
        (38.055, 0.1, None),
        (19.092, 0.04, 1.5194),
        (19.621, 2.992, 1.72916),  # 5
        (-139.892, d6, None),
        (-59.538, 0.04, 1.5194),
        (-90.088, 0.8, 1.834),
        (7.288, 2.427, None),
        (-14.597, 0.835, 1.48749),  # 10
        (9.669, 1.897, 1.80518),
        (-30287.998, d12, None),
        (0.0, 1.0, None),
        (13.442, 0.04, 1.5194),
        (13.284, 1.154, 1.48749),  # 15
        (24.525, d16, None),
        (8.75, 2.923, 1.48749),
        (-29.084, 0.1, None),
        (15.202, 2.49, 1.58913),
        (-14.402, 0.1, None),  # 20
        (-66.558, 2.049, 1.7725),
        (-8.35, 1.542, 1.8061),
        (5.887, d23, None),
        (11.708, 3.489, 1.48749),
        (-39.832, d25, None),  # 25
        (0.0, 0.827, 1.64892),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.5),
        (0.0, 0.99, None),  # 29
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
