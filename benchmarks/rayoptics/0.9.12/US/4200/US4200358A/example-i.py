"""Television zoom lens with two beam splitters, I, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d12, d15, d35
    1: (0.1438, 6.0267, 0.3992, 1.390851),
    2: (4.3472, 1.4222, 0.8004, 1.390843),
    3: (5.5996, 0.6429, 0.3273, 1.390844),
}


def rows(d7, d12, d15, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (-66.9639, 0.5084, 1.80518),  # 1
        (16.6244, 1.4983, 1.60311),
        (-18.5615, 0.0224, None),
        (14.8846, 0.8427, 1.60311),
        (0.0, 0.0224, None),  # 5
        (6.4009, 0.9515, 1.60311),
        (13.6142, d7, None),
        (8.425, 0.1944, 1.713),
        (2.1745, 0.8646, None),
        (-3.2902, 0.1944, 1.713),  # 10
        (2.4903, 0.6742, 1.80518),
        (27.2391, d12, None),
        (-3.2651, 0.1495, 1.762),
        (4.2084, 0.3681, 1.80518),
        (0.0, d15, None),  # 15
        (25.9631, 0.4468, 1.60311),
        (-5.2782, 0.015, None),
        (8.6093, 0.461, 1.60311),
        (-13.978, 0.1047, None),
        (0.0, 1.6449, 1.51633),  # 20
        (0.0, 0.8972, None),
        (4.2149, 0.4336, 1.60311),
        (-179.6943, 0.0224, None),
        (5.2289, 0.4037, 1.60311),
        (-19.3257, 0.1298, None),  # 25
        (-4.8322, 0.1495, 1.80518),
        (9.0354, 1.7346, None),
        (11.3451, 0.4486, 1.6485),
        (-3.2344, 0.0224, None),
        (4.1072, 0.4187, 1.63636),  # 30
        (-6.7594, 0.0603, None),
        (-3.5498, 0.1495, 1.80518),
        (14.6707, 0.1944, None),
        (0.0, 1.0168, 1.63854),
        (0.0, d35, None),  # 35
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
