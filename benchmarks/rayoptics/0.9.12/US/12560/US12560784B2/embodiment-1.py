"""Projection zoom lens, 60 degrees half field, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.38  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d9, d12, d15, d19, d35
    1: (10900.0, 25.079, 29.441, 1.734, 5.512, 6.804, 5.399, 15.068),
    2: (10900.0, 24.082, 28.082, 3.099, 4.791, 10.582, 3.333, 15.068),
    3: (1450.0, 25.436, 29.51, 1.308, 5.512, 6.804, 5.399, 15.068),
    4: (1450.0, 24.453, 28.154, 2.656, 4.791, 10.582, 3.333, 15.068),
    5: (1000.0, 25.194, 29.54, 1.52, 5.512, 6.804, 5.399, 15.068),
    6: (1000.0, 24.609, 28.189, 2.465, 4.791, 10.582, 3.333, 15.068),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-10.37, 0.000273781, -2.15742e-06, 8.79876e-08, -4.03014e-09, 6.94823e-11, -1.34611e-12, 3.83047e-14, -1.7663e-16, -1.68383e-17, 3.88736e-19, -3.41429e-21, 1.11872e-23, 0.0, 0.0),
    2: (-100.0, 0.00019829, 8.09194e-06, -6.74624e-08, -2.39594e-09, -7.38272e-11, 4.31123e-12, -1.56689e-13, 4.09197e-15, -5.09746e-17, 2.11792e-19, 2.37578e-23, 3.02995e-24, 0.0, 0.0),
    20: (0.0, 0.0, -6.19357e-05, 0.0, 2.03376e-07, 0.0, -3.62824e-10, 0.0, -1.28903e-12, 0.0, 7.52849e-15, 0.0, 5.08437e-27, 0.0, 1.94873e-30),
    21: (-11.533, 0.0, -3.73218e-05, 0.0, 2.29999e-07, 0.0, -7.47999e-10, 0.0, 1.36328e-12, 0.0, -2.42971e-16, 0.0, -5.15036e-21, 0.0, 1.88458e-30),
}  # fmt: skip


def rows(d2, d6, d9, d12, d15, d19, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (-31.57, 5.0, 1.53116),  # 1
        (-69.927, d2, None),
        (81.356, 3.0, 1.83481),
        (22.69, 10.537, None),
        (458.537, 2.0, 1.83481),  # 5
        (26.354, d6, None),
        (135.736, 1.5, 1.72916),
        (27.825, 9.5, 1.71736),
        (-60.798, d9, None),
        (81.675, 7.5, 1.80809),  # 10
        (-25.447, 1.5, 1.98612),
        (50.481, d12, None),
        (51.59, 1.4, 1.7725),
        (24.731, 8.5, 1.6727),
        (-35.296, d15, None),  # 15
        (0.0, 1.531, None),
        (-85.133, 2.5, 1.8515),
        (19.584, 4.147, 1.86966),
        (173.628, d19, None),
        (-356.258, 1.5, 1.88202),  # 20
        (48.253, 0.1, None),
        (30.697, 9.0, 1.72825),
        (-25.0, 1.5, 1.90043),
        (29.537, 8.66, 1.48749),
        (-27.531, 0.1, None),  # 25
        (-78.802, 1.2, 2.00069),
        (57.829, 8.6, 1.48749),
        (-32.323, 0.2, None),
        (106.054, 1.2, 2.001),
        (38.114, 8.729, 1.497),  # 30
        (-62.282, 0.2, None),
        (74.967, 11.0, 1.497),
        (-35.71, 2.0, None),
        (0.0, 39.6, 1.5168),
        (0.0, d35, None),  # 35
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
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
