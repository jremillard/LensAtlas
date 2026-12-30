"""Zoom lens, 21 elements, 81.6 to 392 mm, f/4.59 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d20, d22, d28, d36
    1: (8.441, 59.847, 17.93, 26.917, 16.815, 45.837568),
    2: (49.813, 22.57, 17.586, 9.136, 23.327, 53.360698),
    3: (58.145, 3.383, 23.344, 2.573, 26.47, 61.874523),
}


def rows(d7, d15, d20, d22, d28, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (320.893, 2.5, 1.90366),  # 1
        (112.834, 6.507, 1.49782),
        (-3554.736, 0.1, None),
        (115.342, 5.868, 1.49782),
        (1458.395, 0.1, None),  # 5
        (111.883, 5.83, 1.49782),
        (1458.395, d7, None),
        (-4213.036, 2.473, 1.84666),
        (-133.478, 2.0, 1.72916),
        (59.984, 1.578, None),  # 10
        (128.93, 4.222, 1.84666),
        (-77.994, 2.0, 1.72916),
        (77.642, 4.034, None),
        (-57.953, 2.0, 1.788),
        (-3369.986, d15, None),  # 15
        (130.165, 6.0, 1.72916),
        (-68.142, 0.2, None),
        (284.742, 4.725, 1.51823),
        (-50.235, 2.0, 1.95),
        (-241.532, d20, None),  # 20
        (-56.158, 2.0, 1.883),
        (-110.578, d22, None),
        (0.0, 2.0, None),
        (59.819, 2.0, 1.834),
        (40.409, 7.114, 1.5168),  # 25
        (-91.984, 0.1, None),
        (90.161, 2.573, 1.49782),
        (904.396, d28, None),
        (110.032, 2.314, 1.80518),
        (-108.778, 1.5, 1.883),  # 30
        (55.519, 22.382, None),
        (58.247, 1.5, 1.883),
        (30.631, 4.891, 1.60342),
        (598.923, 5.81, None),
        (-34.467, 1.5, 1.883),  # 35
        (-68.483, d36, None),  # 36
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
