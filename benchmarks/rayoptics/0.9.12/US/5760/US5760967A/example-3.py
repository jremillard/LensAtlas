"""Zoom lens, 25 elements, 9 to 396 mm, f/1.75 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d27, d46
    1: (2.72, 181.02, 3.3, 10.44454),
    2: (96.72, 68.99, 21.33, 10.444604),
    3: (127.94, 1.27, 57.83, 10.445532),
}


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (-2535.35, 5.5, 1.62409),  # 1
        (220.34, 1.6, None),
        (234.37, 21.48, 1.43496),
        (-557.29, 20.21, None),
        (311.46, 15.02, 1.43496),  # 5
        (-615.77, 0.3, None),
        (160.85, 15.22, 1.43496),
        (2398.75, 1.0, None),
        (129.19, 6.55, 1.43985),
        (187.5, d10, None),  # 10
        (-2292.0, 2.0, 1.82017),
        (42.43, 6.91, None),
        (-89.57, 1.8, 1.77621),
        (79.59, 3.72, None),
        (-91.85, 1.8, 1.77621),  # 15
        (46.03, 6.98, 1.93306),
        (-251.8, d17, None),
        (202.24, 8.74, 1.49845),
        (-121.69, 0.3, None),
        (120.71, 2.5, 1.85501),  # 20
        (66.74, 11.92, 1.48915),
        (-163.36, 0.2, None),
        (121.25, 10.94, 1.62032),
        (-96.6, 2.5, 1.85501),
        (-261.2, 0.2, None),  # 25
        (90.48, 7.52, 1.48915),
        (510.88, d27, None),
        (0.0, 2.64, None),
        (-71.36, 1.8, 1.79013),
        (19.17, 5.77, 1.81265),  # 30
        (74.85, 6.0, None),
        (-29.47, 1.6, 1.73234),
        (32.71, 8.82, 1.59911),
        (-28.8, 24.0, None),
        (-153.14, 6.44, 1.48915),  # 35
        (-30.96, 0.2, None),
        (-54.49, 2.2, 1.79013),
        (41.22, 7.72, 1.50349),
        (-48.56, 1.1, None),
        (173.49, 7.17, 1.55099),  # 40
        (-27.83, 2.2, 1.81265),
        (-94.9, 0.2, None),
        (63.75, 5.89, 1.51977),
        (-62.21, 5.0, None),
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
