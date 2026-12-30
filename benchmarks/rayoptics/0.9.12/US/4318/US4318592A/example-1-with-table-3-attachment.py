"""Zoom lens with attachment, 21 elements, 37.432 to 367.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d35
    1: (0.8281, 63.25296, 4.0, 65.60632),
    2: (60.5778, 3.488, 4.0152, 65.60678),
}


def rows(d6, d11, d14, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (172.36, 4.0, 1.80518),  # 1
        (77.73, 1.2, None),
        (78.879, 17.0, 1.60311),
        (-350.23, 0.2, None),
        (74.783, 10.25, 1.60311),  # 5
        (280.66, d6, None),
        (138.98, 1.5, 1.713),
        (25.29, 8.42, None),
        (-35.701, 1.5, 1.713),
        (27.166, 5.0, 1.80518),  # 10
        (235.35, d11, None),
        (-38.579, 1.25, 1.7725),
        (50.59, 4.0, 1.80518),
        (-1267.41, d14, None),
        (-273.23, 6.28, 1.51118),  # 15
        (-33.315, 0.3, None),
        (117.91, 8.86, 1.48749),
        (-29.991, 1.4, 1.8061),
        (-97.225, 1.0, None),
        (40.476, 5.48, 1.48749),  # 20
        (180.71, 0.5, None),
        (32.978, 2.2, 1.80518),
        (22.197, 11.31, 1.48749),
        (-92.276, 16.44, None),
        (-41.996, 4.8, 1.72825),  # 25
        (-15.133, 1.2, 1.7725),
        (39.691, 4.39, None),
        (114.74, 7.7, 1.48749),
        (-104.96, 2.0, None),
        (80.589, 1.8, 1.7859),  # 30
        (41.325, 10.35, 1.51633),
        (-230.46, 1.79, None),
        (73.398, 1.6, 1.7552),
        (33.878, 8.84, 1.51118),
        (4453.8, d35, None),  # 35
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
print(json.dumps(out))
