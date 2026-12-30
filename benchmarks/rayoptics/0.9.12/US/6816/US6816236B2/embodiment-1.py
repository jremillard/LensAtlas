"""Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 257.821  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-2003.796, 41.193, 1.52975),  # 1
    (-386.136, 1.377, None),
    (331.627, 32.365, 1.52975),
    (-5239.961, 61.49, None),
    (1027.462, 23.09, 1.49898),  # 5
    (-2245.495, 6.199, None),
    (101.047, 31.801, 1.49898),
    (236.865, 5.544, None),
    (95.702, 35.276, 1.50726),
    (174.526, 5.325, None),  # 10
    (222.906, 8.305, 1.65072),
    (52.634, 38.097, None),
    (0.0, 38.097, None),
    (-52.634, 8.305, 1.65072),
    (-222.906, 5.325, None),  # 15
    (-174.526, 35.276, 1.50726),
    (-95.702, 5.544, None),
    (-236.865, 31.801, 1.49898),
    (-101.047, 6.199, None),
    (2245.495, 23.09, 1.49898),  # 20
    (-1027.462, 61.49, None),
    (5239.961, 32.365, 1.52975),
    (-331.627, 1.377, None),
    (386.136, 41.193, 1.52975),
    (2003.796, 257.821, None),  # 25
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
