"""Zoom lens, 16 elements, 8 to 64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.001, 26.7092, 4.1308, 19.999203),
    2: (17.792, 7.483, 6.565, 20.000577),
    3: (26.914, 3.214, 1.716, 19.993618),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (85.2998, 1.87, 1.78472),  # 1
        (38.1383, 13.8, 1.62299),
        (-380.4945, 0.15, None),
        (39.2209, 8.2, 1.6583),
        (168.6431, d5, None),  # 5
        (195.2821, 0.9, 1.7725),
        (13.5082, 5.0, None),
        (-22.5191, 1.0, 1.72),
        (13.8588, 3.8, 1.80518),
        (0.0, d10, None),  # 10
        (-22.1011, 1.0, 1.6968),
        (-505.3584, d12, None),
        (-83.2775, 3.1, 1.51742),
        (-21.8645, 0.15, None),
        (78.1851, 3.4, 1.51742),  # 15
        (-45.6704, 5.0, None),
        (0.0, 1.6, None),
        (36.8992, 3.4, 1.56883),
        (-130.9824, 2.3, None),
        (-23.0307, 1.2, 1.8061),  # 20
        (-48.7407, 7.7297, None),
        (40.0123, 4.2488, 1.62041),
        (-44.8822, 0.995, None),
        (-59.3863, 2.0835, 1.80518),
        (25.883, 2.4035, None),  # 25
        (0.0, 2.8021, 1.51633),
        (-37.2847, 0.1513, None),
        (138.5316, 3.95, 1.62041),
        (-27.879, 0.1543, None),
        (22.8642, 2.7749, 1.51633),  # 30
        (59.6479, d31, None),  # 31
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
