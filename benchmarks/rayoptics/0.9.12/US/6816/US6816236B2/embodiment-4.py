"""Lithography lens for 1:1 copies, 405 nm, f 1000, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 138.175  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (251.184, 15.704, 1.52975),  # 1
    (-179.532, 5.714, None),
    (152.491, 10.547, 1.52975),
    (484.572, 32.961, None),
    (-898.824, 14.867, 1.49898),  # 5
    (327.806, 8.576, None),
    (36.384, 10.335, 1.49898),
    (112.966, 0.529, None),
    (31.643, 9.156, 1.50726),
    (104.847, 2.211, None),  # 10
    (168.708, 3.541, 1.63776),
    (20.07, 19.414, None),
    (0.0, 19.414, None),
    (-20.07, 3.541, 1.63776),
    (-168.708, 2.211, None),  # 15
    (-104.847, 9.156, 1.50726),
    (-31.643, 0.529, None),
    (-112.966, 10.335, 1.49898),
    (-36.384, 8.576, None),
    (-327.806, 14.867, 1.49898),  # 20
    (898.824, 32.961, None),
    (-484.572, 10.547, 1.52975),
    (-152.491, 5.714, None),
    (179.532, 15.704, 1.52975),
    (-251.184, 138.175, None),  # 25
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
