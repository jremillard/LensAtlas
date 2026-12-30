"""Zoom lens, 17 elements, 81.63 to 195 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d32
    1: (2.81, 33.83, 8.43, 48.523626),
    2: (25.07, 18.69, 1.31, 48.523193),
    3: (34.35, 2.5, 8.22, 48.543988),
}


def rows(d8, d15, d20, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (114.635, 4.85, 1.51633),  # 1
        (189.499, 0.2, None),
        (137.171, 3.4, 1.80518),
        (83.512, 15.86, None),
        (94.213, 10.73, 1.43875),  # 5
        (-510.491, 0.1, None),
        (89.767, 9.13, 1.497),
        (39768.469, d8, None),
        (259.376, 2.0, 1.55963),
        (51.648, 5.39, None),  # 10
        (-156.469, 2.0, 1.7725),
        (35.008, 8.15, 1.80518),
        (5410.398, 2.8, None),
        (-71.88, 2.0, 1.804),
        (349.621, d15, None),  # 15
        (5929.261, 4.53, 1.6968),
        (-78.971, 0.2, None),
        (82.137, 6.88, 1.51633),
        (-82.137, 2.0, 1.80518),
        (-855.134, d20, None),  # 20
        (53.074, 4.19, 1.48749),
        (147.839, 0.1, None),
        (29.898, 6.96, 1.497),
        (124.548, 10.77, None),
        (201.633, 2.06, 1.83481),  # 25
        (23.571, 12.05, None),
        (-69.666, 2.64, 1.54072),
        (-39.948, 14.01, None),
        (-35.518, 2.0, 1.6968),
        (-49.782, 0.1, None),  # 30
        (54.675, 4.82, 1.58913),
        (-1330.563, d32, None),  # 32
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
