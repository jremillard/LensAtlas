"""Zoom lens, 16 elements, 7.6 to 111.49 mm, f/1.52 to 1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 16
EPD = 0.38  # no value depends on it

POSITIONS = {  # d7, d12, d15, d32
    1: (0.39, 52.91, 1.55, 8.002329),
    2: (33.92, 14.8, 6.13, 8.007649),
    3: (49.55, 3.78, 1.53, 7.990716),
}


def rows(d7, d12, d15, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (1169.481, 2.4, 1.81265),  # 1
        (98.429, 10.83, 1.51825),
        (-265.17, 0.2, None),
        (124.037, 8.29, 1.60548),
        (-281.395, 0.2, None),  # 5
        (51.797, 6.46, 1.64254),
        (97.915, d7, None),
        (71.045, 0.9, 1.82017),
        (17.601, 6.01, None),
        (-21.542, 0.9, 1.77621),  # 10
        (18.397, 4.63, 1.85501),
        (-4295.134, d12, None),
        (-27.245, 0.9, 1.79013),
        (31.613, 3.84, 1.85501),
        (1125.345, d15, None),  # 15
        (0.0, 1.6, None),
        (0.0, 4.73, 1.62286),
        (-30.301, 0.2, None),
        (-314.637, 6.99, 1.52033),
        (-19.154, 1.2, 1.83945),  # 20
        (-62.33, 0.2, None),
        (47.509, 5.72, 1.51976),
        (-83.974, 22.0, None),
        (95.84, 1.2, 1.85504),
        (32.514, 2.01, None),  # 25
        (78.907, 4.8, 1.48915),
        (-46.367, 0.2, None),
        (28.293, 5.65, 1.48915),
        (-133.007, 3.8, None),
        (0.0, 29.0, 1.60718),  # 30
        (0.0, 11.2, 1.51825),
        (0.0, d32, None),  # 32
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
