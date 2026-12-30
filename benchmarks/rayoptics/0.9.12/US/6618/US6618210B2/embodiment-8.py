"""Zoom lens, 7 elements, 4.41 to 13.28 mm, f/2.5 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d4, d12, d14
    1: (1e10, 13.9137, 1.11092, 2.567),
    2: (1e10, 5.06449, 4.87076, 5.555),
    3: (1e10, 1.40646, 9.20261, 10.223),
    4: (100.0, 13.9137, 0.81599, 2.86196),
    5: (100.0, 5.06449, 3.95939, 6.46634),
    6: (100.0, 1.40646, 7.45519, 11.97012),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00052742, -1.0626e-05, 1.6927e-07),
    12: (0.0, 0.002306, -8.1827e-06, 8.0844e-06),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-104.2415, 1.2, 1.6935),  # 1
        (5.3, 3.3438, None),
        (8.0044, 1.7471, 1.80809),
        (9.9324, d4, None),
        (0.0, 0.2, None),  # 5
        (12.0603, 1.45, 1.6935),
        (-518.8844, 0.6334, None),
        (5.9602, 2.2477, 1.741),
        (35.0, 1.0, 1.84666),
        (6.0288, 0.9627, None),  # 10
        (8.4031, 0.8, 1.5254),
        (8.0498, d12, None),
        (58.0569, 2.0662, 1.51633),
        (-10.8016, d14, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.36, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2, None),  # 19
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
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
