"""Relay lens, 8 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 0.0001  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.3, 1.5168),  # 1
    (0.0, 3.0, None),
    (0.0, 0.7, 1.5168),
    (0.0, 4.0, None),
    (-220.0, 4.0, 1.84666),  # 5
    (-52.9245, 45.0, None),
    (35.38369, 4.5, 1.8044),
    (0.0, 0.5, None),
    (14.66884, 6.5, 1.79952),
    (0.0, 1.2, 1.76182),  # 10
    (9.389741, 6.16, None),
    (0.0, 6.16, None),
    (-9.38974, 1.2, 1.76182),
    (0.0, 6.5, 1.79952),
    (-14.6688, 0.5, None),  # 15
    (0.0, 4.5, 1.8044),
    (-35.3837, 45.0, None),
    (52.9, 4.0, 1.84666),
    (220.0, 4.0, None),
    (0.0, 0.7, 1.5168),  # 20
    (0.0, 3.0, None),
    (0.0, 2.3, 1.5168),
    (0.0, 0.0, None),  # 23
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
out["m"] = abs(magnification(lens))
print(json.dumps(out))
