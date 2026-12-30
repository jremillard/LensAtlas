"""Lithography lens for 248 nm, 1:10, NA 0.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 900.0664  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (13560.936, 8.0, 1.52113),  # 1
    (222.932, 6.85, None),
    (201.583, 8.0, 1.52113),
    (127.682, 60.0, None),
    (213.442, 24.0, 1.52113),  # 5
    (-197.092, 1.0, None),
    (109.312, 20.0, 1.52113),
    (308.248, 30.0, None),
    (80.091, 20.0, 1.52113),
    (49.108, 40.0, None),  # 10
    (-72.47, 12.0, 1.52113),
    (270.667, 55.0, None),
    (-48.129, 20.0, 1.52113),
    (-63.633, 1.0, None),
    (-416.538, 18.0, 1.52113),  # 15
    (-108.697, 1.0, None),
    (350.352, 16.5, 1.52113),
    (-246.48, 1.0, None),
    (135.104, 18.5, 1.52113),
    (1379.83, 1.0, None),  # 20
    (79.637, 20.0, 1.52113),
    (112.446, 74.5045, None),  # 22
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
