"""Projection zoom lens, 20 elements, 22.93 to 15.29 mm, f/2.34 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 0.75  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20, d27, d39
    1: (2.03, 14.72, 8.62, 19.99, 19.75, 13.37),
    2: (2.03, 17.42, 13.64, 12.28, 25.37, 7.74),
    3: (2.03, 15.43, 22.66, 5.27, 30.88, 2.23),
}


def rows(d6, d14, d16, d20, d27, d39):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (96.63, 5.4, 1.834),  # 1
        (54.86, 15.67, None),
        (98.8, 4.4, 1.834),
        (54.97, 8.88, None),
        (60.59, 19.08, 1.91082),  # 5
        (-4132.63, d6, None),
        (90.2, 3.37, 1.80518),
        (31.44, 14.13, None),
        (219.36, 3.52, 1.80809),
        (43.85, 14.75, None),  # 10
        (75.34, 14.59, 1.48749),
        (-42.61, 0.2, None),
        (-135.24, 2.24, 1.497),
        (65.22, d14, None),
        (-86.84, 2.89, 1.497),  # 15
        (1395.99, d16, None),
        (182.91, 5.11, 1.72916),
        (-79.88, 0.2, None),
        (54.34, 3.12, 1.7859),
        (129.78, d20, None),  # 20
        (-70.95, 1.42, 1.497),
        (34.51, 7.27, None),
        (-53.62, 1.99, 1.48749),
        (111.88, 1.49, None),
        (74.44, 4.18, 1.80809),  # 25
        (-131.65, 1.11, None),
        (0.0, d27, None),
        (160.79, 8.36, 1.437),
        (-32.16, 2.56, None),
        (-28.86, 1.91, 1.7859),  # 30
        (-74.84, 1.0, None),
        (228.12, 6.52, 1.497),
        (-45.11, 3.32, None),
        (71.49, 7.34, 1.437),
        (-63.83, 3.89, None),  # 35
        (-66.19, 1.95, 1.76182),
        (38.78, 2.46, None),
        (44.44, 7.4, 1.437),
        (-109.62, d39, None),
        (50.27, 5.9, 1.618),  # 40
        (0.0, 19.0, None),
        (0.0, 25.0, 1.5168),
        (0.0, 3.0, None),
        (0.0, 1.1, 1.48749),
        (0.0, 0.7, None),  # 45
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
