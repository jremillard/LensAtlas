"""Fisheye projection lens with an image inside, 22 elements, 9.7 mm, f/2.5001 to 2.5001. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.49  # no value depends on it

POSITIONS = {  # d12, d16, d47
    1: (5.8933, 7.1305, 9.23349),
    2: (5.8883, 7.1355, 9.25653),
    3: (5.895, 7.1287, 9.22351),
}


def rows(d12, d16, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (62.6907, 3.5, 1.90366),  # 1
        (34.3224, 13.0219, None),
        (105.4716, 2.5, 1.83481),
        (23.2307, 17.9876, None),
        (-195.2896, 15.0, 1.48749),  # 5
        (-65.9586, 14.0983, None),
        (-136.206, 15.0, 1.72916),
        (-17.527, 0.5838, None),
        (-17.3898, 2.0, 1.80809),
        (156.9563, 1.5042, None),  # 10
        (157.8477, 6.4774, 1.59349),
        (-34.3561, d12, None),
        (138.6027, 15.0, 1.48749),
        (-57.7438, 28.9917, None),
        (-37.2812, 5.0, 1.54072),  # 15
        (222.0757, d16, None),
        (-221.8278, 11.8628, 1.80809),
        (-54.2707, 0.2, None),
        (129.2222, 10.0405, 1.80518),
        (-364.4402, 0.2, None),  # 20
        (50.7681, 13.5732, 1.80518),
        (83.0117, 37.7397, None),
        (550.3961, 15.0, 1.48749),
        (-45.2124, 1.7326, None),
        (-39.0146, 3.3163, 1.834),  # 25
        (53.3015, 71.7587, None),
        (-1075.9659, 7.9176, 1.8042),
        (-74.0975, 0.2, None),
        (148.2711, 5.1939, 1.80809),
        (-279.8658, 4.6958, None),  # 30
        (-118.6414, 2.0, 1.59349),
        (375.4537, 54.2875, None),
        (0.0, 45.6136, None),
        (161.6341, 2.0, 1.80518),
        (68.065, 7.6699, None),  # 35
        (268.9441, 8.1539, 1.55032),
        (-44.8005, 0.972, None),
        (-44.9969, 2.1387, 1.80518),
        (-277.8582, 1.6312, None),
        (109.068, 10.8875, 1.55032),  # 40
        (-52.4594, 0.8188, None),
        (-51.0745, 2.5, 1.80518),
        (-85.991, 4.3155, None),
        (152.0124, 5.6915, 1.72916),
        (-243.696, 10.0, None),  # 45
        (0.0, 95.0, 1.5168),
        (0.0, d47, None),  # 47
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
