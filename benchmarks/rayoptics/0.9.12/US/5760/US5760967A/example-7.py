"""Zoom lens, 25 elements, 10 to 440 mm, f/1.75 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.5  # no value depends on it

POSITIONS = {  # d10, d17, d27, d46
    1: (1.61, 178.2, 3.3, 10.447373),
    2: (91.61, 69.01, 22.49, 10.442312),
    3: (120.62, 2.23, 60.26, 10.383717),
}


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (351.25, 5.5, 1.74618),  # 1
        (176.54, 0.7, None),
        (173.22, 16.1, 1.43496),
        (783.98, 30.06, None),
        (428.99, 11.36, 1.43496),  # 5
        (-1169.74, 0.3, None),
        (205.95, 14.38, 1.43496),
        (2658.3, 0.3, None),
        (138.07, 14.07, 1.49845),
        (386.01, d10, None),  # 10
        (2124.62, 2.0, 1.82017),
        (43.15, 5.13, None),
        (-193.71, 1.8, 1.77621),
        (60.83, 5.06, None),
        (-70.86, 1.8, 1.77621),  # 15
        (48.78, 6.62, 1.93306),
        (-304.69, d17, None),
        (209.91, 8.62, 1.49845),
        (-110.14, 0.3, None),
        (169.61, 2.5, 1.81265),  # 20
        (80.28, 11.39, 1.48915),
        (-148.81, 0.2, None),
        (136.18, 10.25, 1.62032),
        (-102.91, 2.5, 1.85501),
        (-257.73, 0.2, None),  # 25
        (84.2, 6.98, 1.48915),
        (362.3, d27, None),
        (0.0, 3.37, None),
        (-62.09, 1.8, 1.79013),
        (24.88, 5.75, 1.81265),  # 30
        (121.72, 6.2, None),
        (-31.02, 1.6, 1.73234),
        (32.37, 10.58, 1.59911),
        (-28.24, 24.0, None),
        (-206.06, 6.89, 1.48915),  # 35
        (-31.47, 0.2, None),
        (-53.12, 2.2, 1.79013),
        (42.38, 7.83, 1.50349),
        (-50.8, 1.1, None),
        (113.61, 7.33, 1.55099),  # 40
        (-29.41, 2.2, 1.81265),
        (-140.3, 0.2, None),
        (71.53, 5.33, 1.51977),
        (-67.54, 5.0, None),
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
