"""Zoom lens, 19 elements, 29 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d16, d25, d36
    1: (0.71263, 21.68347, 11.62345, 38.402573),
    2: (14.85796, 8.58054, 4.1484, 61.084535),
    3: (45.49712, 0.94922, 5.62527, 74.952953),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    6: (-93.3715, -1.2926e-05, 7.2674e-06, 1.2339e-08, -6.0988e-09, -9.7342e-11, 4.857e-12, 0.0, 2.6005e-14, 0.0, -3.6977e-17),
    13: (0.0941, 0.0, 5.2556e-06, 0.0, 4.4703e-09, 0.0, 4.4116e-11, 0.0, 3.9015e-14, 0.0, 0.0),
    35: (1.4379, -2.7011e-07, -3.9029e-06, 7.9464e-10, -2.4342e-09, 1.6713e-11, 1.5773e-11, 0.0, -2.4836e-14, 0.0, -1.2752e-17),
}  # fmt: skip


def rows(d5, d16, d25, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (179.4636, 2.5, 1.860741),  # 1
        (100.4072, 8.0, 1.61272),
        (667.1932, 0.1, None),
        (66.1632, 9.2, 1.603001),
        (239.6919, d5, None),  # 5
        (178.2769, 1.7, 1.796681),
        (23.6895, 8.0, None),
        (-64.1741, 1.6, 1.840421),
        (20.7275, 8.0, 1.68893),
        (-70.0706, 2.0, None),  # 10
        (-93.6222, 3.5, 1.74),
        (-38.6957, 4.0, None),
        (-21.9206, 1.8, 1.772789),
        (-572.4789, 0.1, None),
        (207.713, 4.0, 1.75692),  # 15
        (-76.0615, d16, None),
        (0.0, 0.8, None),
        (89.1386, 6.5, 1.49782),
        (-69.8525, 0.1, None),
        (522.1863, 4.2, 1.49782),  # 20
        (-88.2673, 0.1, None),
        (172.0845, 4.6, 1.49782),
        (-98.2821, 3.3, None),
        (-39.3269, 1.8, 1.860741),
        (-59.0789, d25, None),  # 25
        (45.0337, 6.0, 1.651599),
        (819.5046, 0.8, None),
        (-382.3683, 1.8, 1.796681),
        (32.579, 12.0, 1.5168),
        (-48.4227, 0.1, None),  # 30
        (-215.8507, 5.35, 1.603001),
        (-59.8844, 5.55, None),
        (-36.326, 1.8, 1.840421),
        (44.7735, 2.0, None),
        (51.7855, 7.0, 1.796681),  # 35
        (-66.6587, d36, None),  # 36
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
print(json.dumps(out))
