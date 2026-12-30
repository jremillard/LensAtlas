"""Fisheye projection lens for a planetarium, 27 elements, 5.18 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.26  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (95.304, 5.37, 1.5168),  # 1
    (37.873, 12.88, None),
    (88.754, 3.02, 1.62041),
    (24.357, 12.79, None),
    (182.335, 2.35, 1.65844),  # 5
    (20.257, 12.93, None),
    (-24.875, 2.01, 1.744),
    (-281.494, 10.53, None),
    (-79.05, 2.01, 1.80518),
    (219.537, 1.37, None),  # 10
    (240.395, 10.17, 1.60342),
    (-31.592, 0.07, None),
    (243.462, 4.92, 1.60342),
    (-93.196, 0.07, None),
    (38.484, 6.9, 1.5168),  # 15
    (718.601, 23.83, None),
    (13.942, 2.01, 1.7552),
    (10.166, 9.45, None),
    (0.0, 1.33, None),
    (2872.66, 1.68, 1.744),  # 20
    (14.802, 2.93, 1.5168),
    (-37.436, 6.87, None),
    (30.428, 4.95, 1.497),
    (-21.769, 0.2, None),
    (-136.321, 2.01, 1.8061),  # 25
    (20.512, 2.35, None),
    (38.83, 4.46, 1.497),
    (-33.882, 0.2, None),
    (28.787, 5.3, 1.497),
    (-39.263, 6.78, None),  # 30
    (0.0, 4.03, 1.5168),
    (0.0, 8.39, None),
    (0.0, 76.47, None),
    (49.676, 8.0, 1.497),
    (-64.928, 0.3, None),  # 35
    (55.221, 6.0, 1.497),
    (-256.735, 3.9, None),
    (-46.785, 4.0, 1.7433),
    (108.213, 3.5, None),
    (59.46, 8.0, 1.497),  # 40
    (-48.172, 0.3, None),
    (26.624, 6.5, 1.497),
    (68.863, 5.06, None),
    (-173.041, 5.2, 1.56883),
    (15.532, 7.45, None),  # 45
    (0.0, 7.45, None),
    (-15.532, 5.2, 1.56883),
    (173.041, 5.06, None),
    (-68.863, 6.5, 1.497),
    (-26.624, 0.3, None),  # 50
    (48.172, 8.0, 1.497),
    (-59.46, 3.5, None),
    (-108.213, 4.0, 1.7433),
    (46.785, 3.9, None),
    (256.735, 6.0, 1.497),  # 55
    (-55.221, 0.3, None),
    (64.928, 8.0, 1.497),
    (-49.676, 13.5, None),
    (0.0, 88.0, 1.5168),
    (0.0, 5.5, None),  # 60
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
