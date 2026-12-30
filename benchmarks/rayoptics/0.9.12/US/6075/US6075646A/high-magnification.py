"""Microscope for two magnifications at once, the high one, 10x, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 32.53  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-3091.4265, 7.0, 1.883),  # 1
    (-36.2706, 1.1591, None),
    (175.0, 3.875, 1.74),
    (29.4149, 9.5, 1.456),
    (-69.206, 0.75, None),  # 5
    (130.0, 9.7, 1.456),
    (-37.6007, 3.875, 1.74),
    (-150.0, 0.765, None),
    (21.9699, 21.8609, 1.497),
    (-34.3172, 4.25, 1.6445),  # 10
    (14.1316, 5.8713, None),
    (20.7081, 8.85, 1.80518),
    (-99.8331, 2.5, 1.66998),
    (22.0184, 186.0, None),
    (39.802, 6.3, 1.48749),  # 15
    (14122.7431, 0.5, None),
    (38.1671, 8.0, 1.497),
    (-2533.7456, 4.0, None),
    (-165.5936, 2.7, 1.67003),
    (26.2271, 152.0121, None),  # 20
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
