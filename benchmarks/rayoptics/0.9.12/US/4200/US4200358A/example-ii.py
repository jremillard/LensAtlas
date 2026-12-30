"""Television zoom lens with two beam splitters, II, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.049  # no value depends on it

POSITIONS = {  # d7, d12, d15, d35
    1: (0.1459, 5.0751, 0.3632, 1.35222),
    2: (3.2813, 1.2755, 1.0274, 1.352259),
    3: (4.6751, 0.546, 0.3632, 1.352112),
}


def rows(d7, d12, d15, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2986, 1.80518),  # 1
        (9.6276, 1.2691, 1.60311),
        (-29.7967, 0.0224, None),
        (21.7056, 0.6719, 1.6935),
        (-54.4699, 0.0224, None),  # 5
        (5.7892, 0.9704, 1.6935),
        (15.9189, d7, None),
        (6.5665, 0.1493, 1.7725),
        (1.8067, 0.6719, None),
        (-2.673, 0.1493, 1.713),  # 10
        (2.2232, 0.5226, 1.80518),
        (31.5507, d12, None),
        (-3.848, 0.1493, 1.7725),
        (10.2036, 0.2986, 1.80518),
        (-35.3124, d15, None),  # 15
        (32.8391, 0.418, 1.60311),
        (-6.2361, 0.0149, None),
        (4.8319, 0.418, 1.60311),
        (272.2644, 0.1493, None),
        (0.0, 1.6423, 1.51633),  # 20
        (0.0, 0.9257, None),
        (5.2951, 0.4628, 1.60311),
        (-12.1817, 0.0224, None),
        (4.0138, 0.418, 1.60311),
        (51.7578, 0.2086, None),  # 25
        (-3.9179, 0.1642, 1.80518),
        (8.8859, 1.5784, None),
        (-19.0651, 0.4479, 1.713),
        (-2.7638, 0.0224, None),
        (2.9272, 0.4778, 1.63636),  # 30
        (-3.8049, 0.0269, None),
        (-3.2541, 0.1493, 1.80518),
        (7.6137, 0.1941, None),
        (0.0, 1.0152, 1.63854),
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
