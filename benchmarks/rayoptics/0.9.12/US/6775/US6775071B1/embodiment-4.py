"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

POSITIONS = {  # d1, d7, d15, d21, d33, d37
    1: (38.765, 117.344, 3.0, 2.614, 21.66, -0.0001104905),
    2: (44.451, 81.41, 34.932, 3.787, 18.803, 9.83533e-05),
    3: (53.283, 52.958, 56.369, 5.228, 15.544, 0.0001541599),
}


def rows(d1, d7, d15, d21, d33, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (107.856, 7.337, 1.48915),
        (-119.7849, 3.971, None),
        (454.1088, 7.857, 1.61639),
        (49.9355, 12.309, None),  # 5
        (64.2291, 6.018, 1.43985),
        (300.8668, d7, None),
        (126.3256, 6.0, 1.61639),
        (56.4062, 6.775, None),
        (81.4055, 8.793, 1.43985),  # 10
        (-83.1434, 1.494, None),
        (-63.8486, 7.0, 1.61639),
        (-133.7944, 15.757, None),
        (330.3809, 7.64, 1.43985),
        (-69.3107, d15, None),  # 15
        (40.1299, 4.652, 1.69417),
        (187.3566, 0.3, None),
        (24.6796, 9.359, 1.72538),
        (20.3802, 1.377, None),
        (39.2697, 2.0, 1.72538),  # 20
        (16.0804, d21, None),
        (0.0, 3.575, None),
        (-30.0984, 2.0, 1.61669),
        (23.9795, 8.757, 1.48915),
        (-18.9682, 3.837, None),  # 25
        (-14.1963, 0.817, 1.61639),
        (101.4717, 4.565, None),
        (1012.5847, 8.419, 1.43985),
        (-18.1103, 0.629, None),
        (69.9749, 4.88, 1.43985),  # 30
        (-123.8898, 0.928, None),
        (61.1846, 4.997, 1.43985),
        (-136.6736, d33, None),
        (0.0, 33.0, 1.61173),
        (0.0, 13.2, 1.51825),  # 35
        (0.0, 0.5, None),
        (0.0, d37, None),  # 37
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
