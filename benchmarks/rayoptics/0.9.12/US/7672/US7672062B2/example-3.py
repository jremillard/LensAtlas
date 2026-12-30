"""Zoom projection lens, 15 elements, focal length 1 to 1.563, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d33
    1: (0.1045, 1.6029, 0.1984, 0.3908, -2.7944e-05),
    2: (0.9246, 0.8877, 0.1949, 0.2895, -4.8146e-05),
    3: (1.2401, 0.6102, 0.1702, 0.2762, -4.22479e-05),
}


def rows(d6, d12, d16, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (10.7768, 0.1282, 1.80518),  # 1
        (3.3732, 0.3811, None),
        (11.0403, 0.2439, 1.48749),
        (-41.5513, 0.0086, None),
        (3.1963, 0.5398, 1.7725),  # 5
        (-63.2413, d6, None),
        (2.5034, 0.0812, 1.497),
        (1.346, 0.4613, None),
        (-10.5895, 0.0726, 1.497),
        (1.2308, 0.1115, None),  # 10
        (1.2724, 0.2318, 1.7725),
        (2.021, d12, None),
        (-1.7519, 0.0484, 1.713),
        (1.7519, 0.37, None),
        (4.2362, 0.1963, 1.80518),  # 15
        (-4.2362, d16, None),
        (4.7461, 0.1735, 1.5168),
        (-5.7329, d18, None),
        (0.0, 1.1006, None),
        (-9.9132, 0.0826, 1.83481),  # 20
        (2.7212, 0.0704, None),
        (3.3538, 0.2667, 1.497),
        (-2.4165, 0.0086, None),
        (3.9504, 0.3544, 1.497),
        (-1.5961, 0.0935, None),  # 25
        (-1.5279, 0.0684, 1.64769),
        (-19.487, 0.0086, None),
        (5.0905, 0.2655, 1.497),
        (-3.0003, 0.0086, None),
        (3.1609, 0.1989, 1.48749),  # 30
        (-36.6159, 0.595, None),
        (0.0, 2.56, 1.51633),
        (0.0, d33, None),  # 33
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
