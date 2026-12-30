"""Zoom lens for near objects at a fixed distance, 17 elements, 14.85 to 101.1 mm, f/2.1 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.74  # no value depends on it
DISTANCE = 692.838  # of the object

POSITIONS = {  # d7, d14, d19, d24, d31
    1: (0.545, 47.61, 2.874, 10.532, 37.387),
    2: (10.032, 31.222, 11.638, 8.669, 37.387),
    3: (12.459, 26.297, 14.811, 7.995, 37.387),
    4: (16.773, 16.196, 22.159, 6.433, 37.387),
    5: (18.67, 11.07, 25.864, 5.965, 37.387),
    6: (19.511, 8.131, 29.544, 4.374, 37.387),
}


def rows(d7, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 2.0, None),
        (84.814, 1.5, 1.80518),
        (38.0, 6.5, 1.6935),
        (713.145, 0.2, None),  # 5
        (34.914, 4.5, 1.67025),
        (84.063, d7, None),
        (44.392, 1.2, 1.7481),
        (17.923, 5.3, None),
        (-80.515, 1.1, 1.7481),  # 10
        (39.416, 0.2, None),
        (33.395, 5.0, 1.80518),
        (-55.0, 1.0, 1.77279),
        (40.347, d14, None),
        (85.366, 2.7, 1.49782),  # 15
        (-26.0, 1.0, 1.80518),
        (-45.897, 0.2, None),
        (35.44, 2.6, 1.49782),
        (-98.669, d19, None),
        (40.094, 1.1, 1.62041),  # 20
        (19.46, 3.6, None),
        (-15.929, 1.1, 1.6172),
        (22.151, 2.6, 1.80518),
        (-24810.241, d24, None),
        (-120.081, 3.5, 1.79668),  # 25
        (-27.887, 0.2, None),
        (1148.998, 5.5, 1.49782),
        (-17.5, 1.0, 1.80518),
        (-42.177, 0.2, None),
        (45.122, 4.0, 1.49782),  # 30
        (-57.782, d31, None),  # 31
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["bf_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["bf_4"] = focus(lens)
out["magnification_4"] = magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["bf_5"] = focus(lens)
out["magnification_5"] = magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_6"] = focus(lens)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
