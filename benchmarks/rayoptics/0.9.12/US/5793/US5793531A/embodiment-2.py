"""Zoom lens, 17 elements, 51.401 to 96.93 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d20, d26, d32
    1: (23.8208, 1.8617, 1.3739, 17.534, 38.011002),
    2: (10.2367, 11.4118, 6.3835, 5.9946, 48.574245),
    3: (1.0, 1.0, 7.2352, 3.0405, 70.255808),
}


def rows(d10, d15, d20, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (71.7883, 1.8, 1.56384),  # 1
        (44.4382, 4.2467, None),
        (76.2619, 7.7875, 1.80384),
        (-324.1666, 3.0561, None),
        (246.0787, 3.6159, 1.79668),  # 5
        (33.6151, 16.3862, None),
        (-37.9973, 1.8, 1.48749),
        (-1007.191, 1.2338, None),
        (65.0019, 2.6418, 1.86074),
        (99.1667, d10, None),  # 10
        (339.241, 4.0252, 1.48749),
        (-67.6902, 0.1, None),
        (65.37, 1.8, 1.80458),
        (40.8771, 5.5029, 1.48749),
        (-234.268, d15, None),  # 15
        (45.5942, 10.457, 1.48749),
        (-39.4738, 1.8, 1.80458),
        (751.2229, 0.388, None),
        (82.5743, 3.601, 1.58144),
        (-261.3018, d20, None),  # 20
        (0.0, 2.0, None),
        (-140.7183, 3.623, 1.86074),
        (-37.0447, 1.8207, 1.58913),
        (34.4894, 3.1623, None),
        (48.5305, 2.0359, 1.72),  # 25
        (54.9193, d26, None),
        (-270.2482, 3.6673, 1.60311),
        (-54.6303, 0.1, None),
        (96.2988, 4.9876, 1.60717),
        (-73.5502, 8.8708, None),  # 30
        (-40.3332, 1.8, 1.80458),
        (-212.0228, d32, None),  # 32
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
