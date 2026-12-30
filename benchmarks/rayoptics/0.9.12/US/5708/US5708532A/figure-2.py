"""Double-sided telecentric measuring lens, magnification -0.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 197.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (163.039, 12.0, 1.4891),  # 1
    (-42.468, 4.0, 1.6072),
    (-219.485, 14.72, None),
    (53.84, 11.4, 1.6413),
    (96.899, 42.58, None),  # 5
    (38.188, 22.78, 1.5848),
    (20.358, 28.07, None),
    (0.0, 23.2, None),
    (-15.845, 11.39, 1.5848),
    (-28.247, 13.5, None),  # 10
    (597.046, 5.7, 1.6413),
    (-40.965, 3.1, None),
    (127.464, 2.0, 1.6072),
    (22.14, 9.6, 1.4891),
    (-130.882, 74.13745, None),  # 15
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
