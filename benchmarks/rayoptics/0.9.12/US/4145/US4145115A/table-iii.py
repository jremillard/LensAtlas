"""Zoom lens, 18 elements, 90 to 175 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d18, d31
    1: (0.447, 23.53, 14.35, 40.29098),
    2: (7.646, 21.281, 9.397, 40.28067),
    3: (17.771, 16.511, 4.044, 40.26213),
    4: (21.793, 13.867, 2.665, 40.26816),
    5: (25.303, 11.086, 1.936, 40.27803),
    6: (28.392, 8.182, 1.751, 40.29416),
    7: (31.134, 5.163, 2.029, 40.31649),
    8: (33.583, 2.04, 2.702, 40.34411),
    9: (34.806, 0.302, 3.217, 40.36222),
}


def rows(d10, d15, d18, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (193.173, 3.5, 1.805),  # 1
        (107.852, 7.8, 1.643),
        (-422.164, 0.3, None),
        (71.823, 3.5, 1.805),
        (52.616, 10.1, 1.487),  # 5
        (3557.617, 2.4, None),
        (-183.735, 3.0, 1.773),
        (326.1, 2.1, None),
        (-408.992, 4.0, 1.757),
        (-125.018, d10, None),  # 10
        (-158.759, 2.0, 1.569),
        (46.015, 4.7, None),
        (-60.81, 2.0, 1.623),
        (38.624, 4.8, 1.728),
        (-750.885, d15, None),  # 15
        (1799.986, 6.5, 1.487),
        (-37.824, 2.0, 1.805),
        (-58.979, d18, None),
        (63.206, 3.392, 1.487),
        (1069.561, 0.569, None),  # 20
        (29.7, 7.453, 1.487),
        (-1988.28, 1.972, 1.689),
        (80.811, 25.135, None),
        (80.998, 3.58, 1.805),
        (395.878, 8.443, None),  # 25
        (-23.362, 2.08, 1.834),
        (37.378, 0.1, None),
        (37.246, 7.29, 1.487),
        (-51.068, 0.071, None),
        (55.817, 4.84, 1.805),  # 30
        (364.939, d31, None),  # 31
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:3]))
out["f_b"] = focal_length(build(table[3:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
table = rows(*POSITIONS[9])
lens = build(table)
out["f_9"] = focal_length(lens)
print(json.dumps(out))
