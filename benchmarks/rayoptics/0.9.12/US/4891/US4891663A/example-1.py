"""Lithography lens for 248 nm, 1:5, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 593.9491  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (2000.527, 8.0, 1.52113),  # 1
    (215.968, 6.85, None),
    (211.06, 8.0, 1.52113),
    (128.641, 60.0, None),
    (195.942, 24.0, 1.52113),  # 5
    (-218.473, 1.0, None),
    (99.751, 20.0, 1.52113),
    (388.304, 30.0, None),
    (76.621, 20.0, 1.52113),
    (50.484, 40.0, None),  # 10
    (-67.422, 12.0, 1.52113),
    (292.877, 60.0, None),
    (-48.915, 20.0, 1.52113),
    (-67.129, 1.0, None),
    (-387.231, 18.0, 1.52113),  # 15
    (-117.983, 1.0, None),
    (307.379, 16.5, 1.52113),
    (-238.794, 1.0, None),
    (139.999, 18.5, 1.52113),
    (1444.435, 1.0, None),  # 20
    (86.822, 20.0, 1.52113),
    (102.183, 75.43394, None),  # 22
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
