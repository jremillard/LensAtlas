"""Zoom lens, 24 elements, 204 to 392 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d14, d21, d26, d45
    1: (1e10, 54.90581, 23.85167, 5.84488, 29.27185, 25.24955, 91.16781),
    2: (1e10, 54.90581, 23.85167, 38.5913, 15.53993, 6.23504, 91.16781),
    3: (1e10, 54.90581, 23.85167, 54.82963, 2.41844, 3.1182, 91.16781),
    4: (1607.6776, 72.39989, 6.35759, 5.84488, 29.27185, 25.24955, 91.16781),
    5: (1607.6776, 72.39989, 6.35759, 38.5913, 15.53993, 6.23504, 91.16781),
    6: (1607.6776, 72.39989, 6.35759, 54.82963, 2.41844, 3.1182, 91.16781),
}


def rows(d7, d12, d14, d21, d26, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (370.787, 5.3, 1.80384),  # 1
        (127.285, 16.0, 1.49782),
        (-684.01, 0.2, None),
        (141.046, 9.5, 1.49782),
        (729.91, 0.2, None),  # 5
        (158.558, 9.5, 1.49782),
        (3054.0, d7, None),
        (-294.108, 2.9, 1.788),
        (141.046, 9.0, None),
        (-452.783, 4.0, 1.84666),  # 10
        (-194.473, 2.9, 1.603),
        (308.66, d12, None),
        (-674.36, 5.4, 1.8044),
        (-113.025, d14, None),
        (699.21, 1.9, 1.6968),  # 15
        (80.551, 2.05, None),
        (749.83, 4.5, 1.84666),
        (-81.072, 1.9, 1.64),
        (148.037, 3.94, None),
        (-61.497, 1.9, 1.64),  # 20
        (-661.36, d21, None),
        (349.981, 3.5, 1.603),
        (-349.981, 0.5, None),
        (623.77, 6.0, 1.603),
        (-52.992, 1.9, 1.79504),  # 25
        (-104.522, d26, None),
        (0.0, 0.0, None),
        (119.718, 2.0, 1.80384),
        (81.535, 4.5, 1.603),
        (-848.55, 0.1, None),  # 30
        (68.648, 4.0, 1.603),
        (159.707, 22.0, None),
        (0.0, 2.27, None),
        (440.216, 3.3, 1.84666),
        (-72.192, 1.6, 1.741),  # 35
        (57.121, 4.5, None),
        (-462.274, 1.6, 1.741),
        (110.561, 4.86, None),
        (286.107, 4.0, 1.49782),
        (-91.116, 0.1, None),  # 40
        (64.829, 6.5, 1.64),
        (-64.829, 1.7, 1.84666),
        (417.363, 3.0, None),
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
