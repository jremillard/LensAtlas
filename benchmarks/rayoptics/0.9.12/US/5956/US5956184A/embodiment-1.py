"""Zoom lens, 21 elements, 29 to 294 mm, f/3.58 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d24, d37
    1: (0.75222, 32.62236, 10.75991, 16.02696, 47.6992),
    2: (20.3038, 19.39953, 11.86056, 11.89951, 71.91354),
    3: (67.81332, 7.81089, 19.73793, 3.66897, 114.45346),
    4: (92.91723, 1.5925, 25.37919, 1.00898, 119.86524),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (4.5923, 4.2348e-06, 2.3254e-06, 2.0608e-07, -4.5243e-09, -7.0334e-11, -3.6054e-12, 0.0, 3.6526e-14),
}  # fmt: skip


def rows(d5, d14, d20, d24, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (139.8843, 2.0, 1.79504),  # 1
        (91.2995, 9.5, 1.49782),
        (-982.2627, 0.1, None),
        (92.0493, 6.0, 1.49782),
        (263.9914, d5, None),  # 5
        (101.9402, 1.7, 1.772789),
        (19.68, 8.5, None),
        (-53.5257, 1.5, 1.772789),
        (58.749, 1.4884, None),
        (40.2792, 6.0, 1.69911),  # 10
        (-48.09, 2.0, None),
        (-23.0675, 1.4, 1.840421),
        (-160.8603, 2.3, 1.69911),
        (-46.517, d14, None),
        (0.0, 2.0, None),  # 15
        (122.5654, 4.5, 1.5168),
        (-46.8045, 0.1, None),
        (39.7988, 5.0, 1.5168),
        (-139.5693, 1.7, 1.834),
        (111.2973, d20, None),  # 20
        (-70.9038, 3.0, 1.648311),
        (-45.0864, 1.2, None),
        (-31.5132, 1.6, 1.603001),
        (-145.9646, d24, None),
        (-229.3568, 1.8, 1.834),  # 25
        (53.2216, 8.0, 1.48749),
        (-45.3031, 0.1, None),
        (42.6916, 9.7111, 1.60311),
        (-64.965, 0.1, None),
        (81.5036, 7.5, 1.48749),  # 30
        (-44.4898, 2.0, 1.834),
        (115.7508, 5.9348, None),
        (347.2845, 1.8, 1.840421),
        (60.1686, 1.0, None),
        (84.985, 11.0, 1.648311),  # 35
        (-22.4971, 1.7, 1.840421),
        (-114.4714, d37, None),  # 37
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
