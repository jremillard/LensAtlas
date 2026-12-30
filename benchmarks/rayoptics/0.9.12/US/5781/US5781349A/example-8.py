"""Zoom lens, 14 elements, 108.73 to 163.09 mm, f/3.6 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d29
    1: (42.38, 187.61281),
    2: (25.53, 216.596974),
    3: (14.3, 245.580284),
}


def rows(d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (310.26, 6.23, 1.51633),  # 1
        (-5026.2, 0.2, None),
        (104.05, 4.5, 1.60311),
        (54.6, 9.02, None),
        (107.96, 10.58, 1.51633),  # 5
        (-477.51, 18.5, None),
        (193.3, 3.0, 1.60311),
        (38.86, 11.63, None),
        (-61.77, 2.8, 1.60311),
        (223.9, 0.2, None),  # 10
        (82.79, 5.11, 1.834),
        (-3717.41, d12, None),
        (0.0, 4.11, None),
        (284.69, 5.74, 1.6968),
        (-165.89, 3.47, None),  # 15
        (-59.23, 3.0, 1.7859),
        (-80.13, 0.52, None),
        (117.58, 5.56, 1.51823),
        (-445.97, 16.97, None),
        (-161.61, 2.97, 1.8061),  # 20
        (104.1, 2.12, None),
        (107.88, 7.81, 1.497),
        (-140.97, 0.2, None),
        (276.79, 2.97, 1.834),
        (131.43, 2.66, None),  # 25
        (1419.51, 5.87, 1.51633),
        (-97.28, 0.16, None),
        (-1325.52, 5.8, 1.51633),
        (-104.08, d29, None),  # 29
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
