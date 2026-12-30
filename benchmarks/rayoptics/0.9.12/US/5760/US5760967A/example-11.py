"""Zoom lens, 25 elements, 9 to 396 mm, f/1.75 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d27, d46
    1: (2.2, 181.02, 3.3, 10.450822),
    2: (96.2, 68.99, 21.33, 10.450133),
    3: (127.42, 1.27, 57.83, 10.454272),
}


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (-12195.181, 5.5, 1.62409),  # 1
        (205.281, 1.42, None),
        (215.639, 21.06, 1.43496),
        (-761.401, 25.68, None),
        (303.002, 16.1, 1.43496),  # 5
        (-635.93, 0.3, None),
        (167.675, 16.11, 1.43496),
        (4194.02, 1.0, None),
        (133.825, 7.07, 1.43985),
        (206.204, d10, None),  # 10
        (-2292.006, 2.0, 1.82017),
        (42.438, 6.91, None),
        (-89.578, 1.8, 1.77621),
        (79.593, 3.72, None),
        (-91.851, 1.8, 1.77621),  # 15
        (46.032, 6.98, 1.93306),
        (-251.802, d17, None),
        (202.243, 8.74, 1.49845),
        (-121.699, 0.3, None),
        (120.712, 2.5, 1.85501),  # 20
        (66.746, 11.92, 1.48915),
        (-163.367, 0.2, None),
        (121.255, 10.94, 1.62032),
        (-96.607, 2.5, 1.85501),
        (-261.202, 0.2, None),  # 25
        (90.484, 7.52, 1.48915),
        (510.884, d27, None),
        (0.0, 2.64, None),
        (-71.361, 1.8, 1.79013),
        (19.175, 5.77, 1.81265),  # 30
        (74.856, 6.0, None),
        (-29.479, 1.6, 1.73234),
        (32.711, 8.82, 1.59911),
        (-28.807, 24.0, None),
        (-153.141, 6.44, 1.48915),  # 35
        (-30.966, 0.2, None),
        (-54.491, 2.2, 1.79013),
        (41.225, 7.72, 1.50349),
        (-48.561, 1.1, None),
        (173.495, 7.17, 1.55099),  # 40
        (-27.83, 2.2, 1.81265),
        (-94.901, 0.2, None),
        (63.753, 5.89, 1.51977),
        (-62.214, 5.0, None),
        (0.0, 50.0, 1.51825),  # 45
        (0.0, d46, None),  # 46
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
