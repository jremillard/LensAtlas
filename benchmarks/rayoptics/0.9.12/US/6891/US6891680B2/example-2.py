"""Zoom lens, 24 elements, 204 to 392 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d14, d21, d26, d45
    1: (1e10, 33.09192, 23.06833, 6.3415, 38.9007, 9.86848, 106.23003),
    2: (1e10, 33.09192, 23.06833, 30.23978, 20.18608, 4.68483, 106.23003),
    3: (1e10, 33.09192, 23.06833, 42.06173, 2.38896, 10.66, 106.23003),
    4: (1615.9983, 44.4275, 11.73272, 6.3415, 38.9007, 9.86848, 106.23003),
    5: (1615.9983, 44.4275, 11.73272, 30.23978, 20.18608, 4.68483, 106.23003),
    6: (1615.9983, 44.4275, 11.73272, 42.06173, 2.38896, 10.66, 106.23003),
}


def rows(d7, d12, d14, d21, d26, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (307.3433, 5.3, 1.80384),  # 1
        (105.1555, 17.0, 1.49782),
        (-597.7919, 0.2, None),
        (123.4141, 11.0, 1.49782),
        (2021.0593, 0.2, None),  # 5
        (139.0111, 9.5, 1.49782),
        (5459.3449, d7, None),
        (-312.989, 2.9, 1.788),
        (129.3204, 9.0, None),
        (-521.764, 4.0, 1.84666),  # 10
        (-183.5824, 2.9, 1.603),
        (309.1483, d12, None),
        (-572.7124, 6.0, 1.8044),
        (-109.8916, d14, None),
        (-37746.882, 1.9, 1.6968),  # 15
        (78.6678, 3.0, None),
        (886.9739, 4.5, 1.84666),
        (-81.1191, 1.9, 1.64),
        (148.3783, 5.0, None),
        (-60.7376, 1.9, 1.64),  # 20
        (-242.9932, d21, None),
        (232.1951, 3.5, 1.603),
        (-232.1951, 0.5, None),
        (-558.3594, 6.0, 1.603),
        (-60.4971, 1.9, 1.79504),  # 25
        (-125.7892, d26, None),
        (0.0, 0.0, None),
        (116.7579, 2.0, 1.80384),
        (94.2184, 4.5, 1.603),
        (-1221.5662, 0.1, None),  # 30
        (72.2443, 4.0, 1.603),
        (139.6178, 22.0, None),
        (0.0, 1.75, None),
        (440.216, 3.3, 1.84666),
        (-72.192, 1.6, 1.741),  # 35
        (57.121, 4.5, None),
        (-462.274, 1.6, 1.741),
        (110.561, 4.75, None),
        (297.063, 4.0, 1.49782),
        (-93.6283, 0.1, None),  # 40
        (64.9661, 6.5, 1.64),
        (-64.9661, 1.7, 1.84666),
        (475.734, 3.0, None),
        (0.0, 2.0, 1.5168),
        (0.0, d45, None),  # 45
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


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
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
