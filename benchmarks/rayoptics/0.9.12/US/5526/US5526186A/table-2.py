"""Zoom projection lens, 15 elements, 84 to 151 mm, f/2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d14, d18, d29
    1: (9073.3, 0.743, 26.245, 4.608, 166.9937),
    2: (9073.3, 13.738, 16.791, 1.067, 166.9969),
    3: (9073.3, 25.152, 1.86, 4.584, 167.0075),
    4: (4546.1, 2.248, 26.245, 4.608, 166.9962),
    5: (4546.1, 15.244, 16.791, 1.067, 167.0003),
    6: (4546.1, 26.658, 1.86, 4.584, 167.0139),
}


def rows(d5, d14, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (136.3373, 3.0, 1.84666),  # 1
        (81.7, 14.8, 1.62041),
        (603.5928, 0.1, None),
        (75.8233, 12.2, 1.62041),
        (333.569, d5, None),  # 5
        (105.4418, 1.7, 1.835),
        (33.4735, 15.0, None),
        (-202.8521, 1.7, 1.7725),
        (69.5142, 0.1, None),
        (53.5379, 8.5, 1.80518),  # 10
        (13275.244, 5.85, None),
        (-54.7758, 2.0, 1.7725),
        (-230.5387, 4.5, 1.80518),
        (-98.9369, d14, None),
        (222.4063, 2.0, 1.835),  # 15
        (74.4122, 2.5, None),
        (90.0707, 8.3, 1.8061),
        (-138.7028, d18, None),
        (0.0, 30.3, None),
        (269.7197, 6.7, 1.835),  # 20
        (-128.4455, 1.8, None),
        (-110.7413, 2.0, 1.84666),
        (87.3927, 20.756, None),
        (0.0, 27.0, None),
        (566.1143, 22.7, 1.56907),  # 25
        (-89.764, 1.0, None),
        (188.3134, 5.0, 1.835),
        (89.1702, 27.7, 1.56907),
        (-263.257, d29, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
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
