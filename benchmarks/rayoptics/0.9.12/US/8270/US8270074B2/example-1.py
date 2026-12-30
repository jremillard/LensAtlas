"""Fisheye projection lens for a planetarium, 27 elements, 5.73 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.29  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (116.336, 6.0, 1.5168),  # 1
    (43.902, 13.95, None),
    (110.039, 3.34, 1.62041),
    (26.322, 14.45, None),
    (363.038, 2.6, 1.65844),  # 5
    (23.891, 14.5, None),
    (-26.799, 2.3, 1.744),
    (-82.792, 12.05, None),
    (-52.611, 2.23, 1.80518),
    (457.099, 1.6, None),  # 10
    (554.594, 10.8, 1.60342),
    (-35.417, 0.2, None),
    (2085.784, 6.15, 1.60342),
    (-69.0, 0.2, None),
    (50.03, 7.6, 1.5168),  # 15
    (-498.56, 31.3, None),
    (13.444, 2.3, 1.7552),
    (10.311, 10.4, None),
    (0.0, 1.8, None),
    (-141.634, 1.86, 1.744),  # 20
    (16.011, 2.83, 1.5168),
    (-31.425, 8.02, None),
    (28.164, 5.0, 1.497),
    (-25.092, 0.25, None),
    (-194.558, 2.4, 1.8061),  # 25
    (20.703, 2.6, None),
    (38.207, 4.9, 1.497),
    (-32.563, 0.4, None),
    (39.116, 5.5, 1.497),
    (-43.053, 19.25, None),  # 30
    (0.0, 91.51, None),
    (90.371, 10.5, 1.497),
    (-77.948, 3.5, None),
    (76.255, 7.8, 1.497),
    (-186.743, 5.0, None),  # 35
    (-58.6, 5.2, 1.7433),
    (108.622, 1.2, None),
    (67.212, 10.4, 1.497),
    (-60.485, 0.3, None),
    (34.255, 8.5, 1.497),  # 40
    (191.463, 9.4, None),
    (-314.203, 6.7, 1.56883),
    (18.876, 7.58, None),
    (0.0, 7.58, None),
    (-18.876, 6.7, 1.56883),  # 45
    (314.203, 9.4, None),
    (-191.463, 8.5, 1.497),
    (-34.255, 0.3, None),
    (60.485, 10.4, 1.497),
    (-67.212, 1.2, None),  # 50
    (-108.622, 5.2, 1.7433),
    (58.6, 5.0, None),
    (186.743, 7.8, 1.497),
    (-76.255, 3.5, None),
    (77.948, 10.5, 1.497),  # 55
    (-90.37, 12.0, None),
    (0.0, 60.0, 1.5168),
    (0.0, 40.01953, None),  # 58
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
