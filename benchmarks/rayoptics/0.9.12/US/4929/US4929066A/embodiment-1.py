"""Telecentric copying lens, 7 elements, magnification -1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 127.39  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (352.25, 6.3, 1.603),  # 1
    (-116.5, 0.6, None),
    (45.87, 14.7, 1.62),
    (545.0, 21.1, None),
    (-68.9, 6.3, 1.616),  # 5
    (33.95, 29.3, None),
    (72.0, 8.0, 1.486),
    (-72.0, 29.3, None),
    (-33.95, 6.3, 1.616),
    (68.9, 21.1, None),  # 10
    (-545.0, 14.7, 1.62),
    (-45.87, 0.6, None),
    (116.5, 6.3, 1.603),
    (-352.25, 127.239, None),  # 14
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
