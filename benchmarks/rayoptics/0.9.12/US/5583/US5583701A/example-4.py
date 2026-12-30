"""Zoom lens, 17 elements, 35.301 to 79.949 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d29, d33
    1: (1.3, 12.456, 13.021, 2.382, 42.755863),
    2: (8.938, 6.165, 5.906, 18.109, 42.758341),
    3: (17.213, 1.032, 1.097, 28.263, 42.755717),
}


def rows(d5, d14, d21, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (199.9427, 2.5113, 1.80518),  # 1
        (74.6133, 7.0204, 1.6968),
        (-236.6553, 0.0858, None),
        (36.9653, 5.1241, 1.497),
        (77.7651, d5, None),  # 5
        (83.1832, 1.7538, 1.835),
        (21.4614, 4.3122, None),
        (302.9515, 1.8175, 1.734),
        (36.085, 2.847, 1.84666),
        (70.9384, 3.5658, None),  # 10
        (-27.7646, 1.6712, 1.6779),
        (263.6521, 0.0928, None),
        (85.7595, 2.6072, 1.80518),
        (-93.3607, d14, None),
        (0.0, 0.999, None),  # 15
        (200.6828, 2.5817, 1.835),
        (-79.8061, 0.0971, None),
        (70.9512, 2.7429, 1.835),
        (-208.6636, 3.0497, None),
        (-37.0252, 1.8928, 1.7618),  # 20
        (-342.4607, d21, None),
        (86.4438, 4.5619, 1.835),
        (-78.0725, 1.742, None),
        (-2498.2162, 2.8438, 1.80518),
        (42.6368, 2.1854, None),  # 25
        (146.042, 4.6011, 1.81554),
        (-37.2472, 0.3298, None),
        (-39.0081, 1.55, 1.874),
        (-98.121, d29, None),
        (121.635, 4.9551, 1.7432),  # 30
        (-64.4333, 2.0409, None),
        (-40.8893, 2.0542, 1.80518),
        (-78.4896, d33, None),  # 33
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
