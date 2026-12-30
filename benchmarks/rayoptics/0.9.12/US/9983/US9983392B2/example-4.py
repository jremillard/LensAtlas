"""Projection zoom lens, 16 elements, 30.03 to 20.27 mm, f/2.33 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d14, d19, d31
    1: (5.95, 19.87, 25.47, 2.44, 14.1),
    2: (5.91, 31.51, 13.88, 8.41, 8.13),
    3: (9.06, 38.23, 4.0, 15.54, 1.0),
}


def rows(d8, d12, d14, d19, d31):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (82.48, 9.58, 1.5168),  # 1
        (-10423.68, 0.2, None),
        (64.18, 2.77, 1.58913),
        (31.84, 9.03, None),
        (96.55, 2.14, 1.7433),  # 5
        (38.29, 12.24, None),
        (-42.99, 2.09, 1.58144),
        (501.3, d8, None),
        (-56.82, 2.8, 1.80809),
        (93.06, 2.89, None),  # 10
        (156.12, 7.84, 1.91082),
        (-46.18, d12, None),
        (72.04, 4.07, 1.7433),
        (-239.38, d14, None),
        (-110.96, 1.46, 1.60311),  # 15
        (34.7, 2.63, None),
        (40.53, 3.03, 1.80809),
        (112.5, 2.96, None),
        (0.0, d19, None),
        (29.18, 8.55, 1.497),  # 20
        (-49.69, 4.13, None),
        (-33.52, 1.5, 1.65844),
        (27.82, 5.91, None),
        (118.12, 5.61, 1.497),
        (-43.24, 0.2, None),  # 25
        (59.97, 9.25, 1.497),
        (-29.1, 0.35, None),
        (-39.5, 1.76, 1.8061),
        (52.88, 3.03, None),
        (77.18, 6.38, 1.497),  # 30
        (-60.35, d31, None),
        (49.91, 5.75, 1.618),
        (-285.13, 17.97, None),
        (0.0, 25.0, 1.5168),
        (0.0, 3.0, None),  # 35
        (0.0, 1.1, 1.48749),
        (0.0, 0.7, None),  # 37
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
