"""Zoom lens, 18 elements, 16 to 192 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d15, d18, d32
    1: (8.287, 70.25, 2.201, 29.54932),
    2: (53.062, 14.815, 12.866, 29.56019),
    3: (74.968, 3.576, 2.198, 29.54819),
}


def rows(d8, d15, d18, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (432.916, 3.5, 1.78472),  # 1
        (133.442, 3.5, None),
        (163.874, 14.0, 1.48749),
        (-211.889, 0.2, None),
        (99.31, 14.0, 1.48749),  # 5
        (-1707.74, 0.2, None),
        (61.218, 8.0, 1.48749),
        (73.005, d8, None),
        (-111.268, 1.5, 1.63854),
        (40.356, 5.0, None),  # 10
        (502.478, 1.0, 1.63854),
        (30.754, 5.0, None),
        (-76.121, 0.8, 1.54771),
        (24.92, 3.5, 1.78472),
        (154.049, d15, None),  # 15
        (-38.093, 1.2, 1.51633),
        (30.077, 2.8, 1.53256),
        (0.0, d18, None),
        (247.38, 3.1, 1.51633),
        (-58.53, 0.1, None),  # 20
        (92.912, 2.6, 1.51633),
        (-168.781, 1.132, None),
        (30.727, 16.0, 1.51633),
        (-26.889, 1.8, 1.788),
        (-93.127, 0.5, None),  # 25
        (29.94, 5.0, 1.51633),
        (77.872, 1.8, 1.80518),
        (20.027, 18.0, None),
        (65.428, 5.0, 1.51633),
        (-87.248, 0.5, None),  # 30
        (43.09, 3.0, 1.51633),
        (147.083, d32, None),  # 32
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
