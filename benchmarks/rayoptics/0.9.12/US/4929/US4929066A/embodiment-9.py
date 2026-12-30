"""Telecentric copying lens, 11 elements, magnification -1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 111.37  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (457.4, 3.5, 1.648),  # 1
    (120.0, 12.5, 1.694),
    (-144.7, 0.5, None),
    (59.35, 16.0, 1.694),
    (1850.0, 22.65, None),  # 5
    (-78.75, 5.0, 1.62),
    (-30.2, 1.8, 1.595),
    (41.15, 30.8, None),
    (98.9, 8.6, 1.62),
    (-98.9, 30.7, None),  # 10
    (-42.1, 5.0, 1.62),
    (-19.0, 1.8, 1.613),
    (82.6, 22.65, None),
    (0.0, 16.0, 1.694),
    (-60.55, 0.5, None),  # 15
    (144.7, 12.5, 1.694),
    (-120.0, 3.5, 1.651),
    (-457.4, 111.813, None),  # 18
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
