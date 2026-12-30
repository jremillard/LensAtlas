"""Telecentric copying lens, 11 elements, magnification -1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 118.38  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (455.3, 6.8, 1.694),  # 1
    (-144.0, 0.6, None),
    (58.45, 12.3, 1.694),
    (-144.0, 3.8, 1.651),
    (2100.0, 22.4, None),  # 5
    (-77.75, 1.8, 1.613),
    (18.45, 5.0, 1.62),
    (41.0, 30.8, None),
    (98.45, 8.6, 1.62),
    (-98.45, 30.8, None),  # 10
    (-41.0, 5.0, 1.62),
    (-18.45, 1.8, 1.613),
    (77.75, 22.4, None),
    (-2100.0, 3.8, 1.651),
    (144.0, 12.3, 1.694),  # 15
    (-58.4, 0.6, None),
    (144.0, 6.8, 1.694),
    (-455.3, 118.02, None),  # 18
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
