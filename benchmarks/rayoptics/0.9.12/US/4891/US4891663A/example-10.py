"""Lithography lens for 248 nm, 1:10, NA 0.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 628.0156  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (422.756, 8.0, 1.52113),  # 1
    (150.109, 6.85, None),
    (1880.246, 8.0, 1.52113),
    (191.73, 20.0, None),
    (201.773, 24.0, 1.52113),  # 5
    (-198.369, 1.0, None),
    (221.404, 20.0, 1.52113),
    (14386.6, 85.0, None),
    (62.746, 20.0, 1.52113),
    (43.854, 55.0, None),  # 10
    (-123.923, 12.0, 1.52113),
    (90.04, 30.0, None),
    (-36.999, 20.0, 1.52113),
    (-49.482, 27.5, None),
    (-519.716, 18.0, 1.52113),  # 15
    (-110.023, 1.0, None),
    (311.39, 16.5, 1.52113),
    (-265.186, 1.0, None),
    (121.675, 18.5, 1.52113),
    (746.328, 1.0, None),  # 20
    (68.124, 20.0, 1.52113),
    (122.498, 72.06527, None),  # 22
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
