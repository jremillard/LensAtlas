"""Zoom lens, 26 elements, 9 to 396 mm, f/1.75 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 28
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d27, d46
    1: (2.77, 181.6, 3.3, 10.44671),
    2: (96.77, 69.57, 21.33, 10.44515),
    3: (127.99, 1.85, 57.83, 10.40064),
}


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (407.15, 5.5, 1.72311),  # 1
        (178.51, 0.7, None),
        (179.05, 10.78, 1.43496),
        (296.67, 25.5, None),
        (243.76, 19.77, 1.43496),  # 5
        (-616.16, 0.3, None),
        (209.13, 14.71, 1.43496),
        (9704.09, 0.3, None),
        (128.46, 11.94, 1.49845),
        (260.17, d10, None),  # 10
        (4023.52, 2.0, 1.82017),
        (45.38, 6.48, None),
        (-126.52, 1.8, 1.77621),
        (62.77, 5.48, None),
        (-82.2, 1.8, 1.77621),  # 15
        (49.76, 6.55, 1.93306),
        (-265.81, d17, None),
        (188.04, 8.14, 1.49845),
        (-114.16, 0.3, None),
        (146.94, 2.5, 1.85501),  # 20
        (75.16, 10.57, 1.48915),
        (-154.73, 0.2, None),
        (132.35, 9.51, 1.62032),
        (-101.15, 2.5, 1.85501),
        (-261.67, 0.2, None),  # 25
        (85.31, 6.8, 1.48915),
        (437.21, d27, None),
        (0.0, 3.71, None),
        (-67.77, 1.8, 1.79013),
        (19.8, 5.95, 1.81265),  # 30
        (82.24, 5.95, None),
        (-30.36, 1.6, 1.73234),
        (30.5, 9.09, 1.59911),
        (-29.62, 24.0, None),
        (-265.91, 6.95, 1.48915),  # 35
        (-31.29, 0.2, None),
        (-53.44, 2.2, 1.79013),
        (42.93, 7.93, 1.50349),
        (-46.33, 1.1, None),
        (154.81, 7.15, 1.55099),  # 40
        (-28.84, 2.2, 1.81265),
        (-111.8, 0.2, None),
        (68.31, 5.68, 1.51977),
        (-64.11, 5.0, None),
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
