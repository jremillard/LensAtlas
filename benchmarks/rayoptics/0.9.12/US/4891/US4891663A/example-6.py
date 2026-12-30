"""Lithography lens for 248 nm, 1:10, NA 0.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 599.9915  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (419.004, 8.0, 1.52113),  # 1
    (121.565, 6.85, None),
    (575.567, 8.0, 1.52113),
    (130.691, 60.0, None),
    (243.521, 24.0, 1.52113),  # 5
    (-189.899, 1.0, None),
    (178.626, 20.0, 1.52113),
    (-587.514, 30.0, None),
    (70.167, 20.0, 1.52113),
    (49.06, 55.0, None),  # 10
    (-80.629, 12.0, 1.52113),
    (162.193, 30.0, None),
    (-38.345, 20.0, 1.52113),
    (-53.859, 1.0, None),
    (-486.676, 18.0, 1.52113),  # 15
    (-88.984, 1.0, None),
    (282.794, 16.5, 1.52113),
    (-231.051, 1.0, None),
    (120.605, 18.5, 1.52113),
    (572.79, 1.0, None),  # 20
    (68.11, 20.0, 1.52113),
    (103.072, 64.11736, None),  # 22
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
