"""Zoom lens, 17 elements, 16.149 to 31.839 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.81  # no value depends on it

POSITIONS = {  # d2, d9, d12, d23, d26
    1: (0.788, 10.743, 21.517, 3.282, 5.996),
    2: (12.535, 5.003, 10.404, 8.967, 7.16),
    3: (24.97, 1.313, 2.709, 15.214, 10.411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 3.5199e-05, -1.1916e-07, 3.4064e-10, -6.6773e-13, 4.5909e-16),
    6: (0.0, 2.9989e-05, -1.3123e-07, 3.6001e-10, -8.8214e-13, 7.2946e-16),
    13: (0.0, -5.7889e-06, -6.6072e-09, 2.6841e-11, -3.4023e-14, 0.0),
    14: (0.0, 4.3155e-06, 2.2768e-10, 2.3434e-11, 0.0, 0.0),
    29: (0.0, -3.2438e-05, 9.3786e-08, -7.9706e-11, -2.0838e-13, 0.0),
    30: (0.0, -2.4917e-05, 1.0185e-07, -7.8851e-11, -1.5816e-13, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (112.035, 9.797, 1.5168),  # 1
        (43981.585, d2, None),
        (247.707, 2.757, 1.66672),
        (20.973, 10.381, None),
        (656.496, 2.626, 1.58313),  # 5
        (58.066, 7.479, None),
        (-34.706, 1.72, 1.497),
        (131.474, 4.834, 2.001),
        (-170.678, d9, None),
        (81.006, 1.72, 1.59349),  # 10
        (44.945, 4.096, 1.90366),
        (102.747, d12, None),
        (163.413, 3.552, 1.58313),
        (-136.726, 4.239, None),
        (0.0, 3.422, None),  # 15
        (-196.202, 2.101, 1.72342),
        (56.94, 10.414, 1.59282),
        (-61.456, 0.263, None),
        (130.807, 11.188, 1.497),
        (-38.205, 0.263, None),  # 20
        (64.502, 2.101, 1.738),
        (21.084, 11.678, 1.59282),
        (320.002, d23, None),
        (217.453, 1.26, 1.762),
        (16.433, 4.062, 1.84666),  # 25
        (25.892, d26, None),
        (27.994, 10.461, 1.497),
        (-36.756, 0.815, None),
        (-120.666, 1.969, 1.8086),
        (0.0, 19.841, None),  # 30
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
