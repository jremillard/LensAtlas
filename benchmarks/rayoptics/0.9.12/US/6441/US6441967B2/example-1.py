"""Zoom lens, 12 elements, 17.259 to 34 mm, f/3.6 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d12, d21
    1: (1e10, 28.43082, 5.19765, 38.4796),
    2: (1e10, 12.78091, 5.19765, 46.68786),
    3: (1e10, 0.99036, 5.19765, 58.05315),
    4: (194.2919, 32.39782, 1.23064, 38.4796),
    5: (201.7339, 16.60395, 1.37461, 46.68786),
    6: (202.1591, 4.97107, 1.21693, 58.05315),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.5041, 7.1298e-06, -2.1091e-09, 3.335e-11, -2.4539e-14),
}  # fmt: skip


def rows(d9, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (50.8647, 2.5, 1.794997),  # 1
        (19.4698, 7.0, None),
        (44.6225, 0.1, 1.50625),
        (28.5637, 2.0, 1.794997),
        (22.175, 8.2, None),  # 5
        (-121.0976, 1.7, 1.744),
        (49.6768, 6.8, None),
        (58.0531, 4.5, 1.79504),
        (-148.4701, d9, None),
        (51.4552, 1.0, 1.788),  # 10
        (22.8785, 3.8, 1.50137),
        (-55.6169, d12, None),
        (0.0, 1.5, None),
        (17.6455, 14.2, 1.53996),
        (-26.1699, 1.3, 1.794997),  # 15
        (30.7167, 0.7, None),
        (78.5727, 1.3, 1.834),
        (14.0744, 5.3, 1.49782),
        (-23.1281, 0.1, None),
        (162.2331, 1.6, 1.53996),  # 20
        (-162.2331, d21, None),  # 21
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
