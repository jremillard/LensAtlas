"""Double-sided telecentric measuring lens, magnification -1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 74.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (130.882, 9.6, 1.4891),  # 1
    (-22.14, 2.0, 1.6072),
    (-127.464, 3.1, None),
    (40.965, 5.7, 1.6413),
    (-597.046, 13.5, None),  # 5
    (28.247, 11.39, 1.5848),
    (15.845, 23.2, None),
    (0.0, 23.2, None),
    (-15.845, 11.39, 1.5848),
    (-28.247, 13.5, None),  # 10
    (597.046, 5.7, 1.6413),
    (-40.965, 3.1, None),
    (127.464, 2.0, 1.6072),
    (22.14, 9.6, 1.4891),
    (-130.882, 73.48446, None),  # 15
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
out["object_image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
