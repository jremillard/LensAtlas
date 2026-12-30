"""Zoom lens for a fixed object to image distance, film scanning, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

POSITIONS = {  # d6, d14, d27, d29
    1: (57.202, 8.642, 18.998, 30.7),
    2: (18.765, 16.558, 49.518, 30.6956),
    3: (7.794, 4.92, 72.128, 30.68943),
}


def rows(d6, d14, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 8.0, None),
        (-2618.281, 4.0, 1.75),
        (59.123, 8.281, None),
        (85.194, 7.0, 1.80518),  # 5
        (-2689.401, d6, None),
        (42.782, 5.104, 1.72825),
        (565.7, 0.712, None),
        (29.061, 2.0, 1.69895),
        (19.023, 1.098, None),  # 10
        (19.056, 6.907, 1.4931),
        (-81.617, 2.0, 1.58144),
        (23.361, 2.0, None),
        (0.0, d14, None),
        (-43.613, 6.59, 1.4931),  # 15
        (-18.902, 5.0, 1.6393),
        (58.691, 1.175, None),
        (74.652, 8.177, 1.4931),
        (-39.793, 1.075, None),
        (39.752, 11.044, 1.4931),  # 20
        (-60.357, 0.7, None),
        (0.0, 5.0, 1.5168),
        (0.0, 2.0, None),
        (49.803, 7.953, 1.84666),
        (-98.871, 2.43, None),  # 25
        (-45.196, 3.0, 1.72151),
        (31.077, d27, None),
        (0.0, 11.26, 1.5168),
        (0.0, d29, None),  # 29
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
