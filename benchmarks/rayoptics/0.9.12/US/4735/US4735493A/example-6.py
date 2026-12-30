"""Zoom lens, 10 elements, 100 to 171.6 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d18
    1: (51.39, 24.311, 136.990101),
    2: (22.542, 11.92, 168.336773),
    3: (3.538, 5.307, 203.630057),
}


def rows(d8, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (266.028, 10.47, 1.6134),  # 1
        (858.511, 0.35, None),
        (214.852, 4.78, 1.7859),
        (58.924, 24.64, None),
        (-494.705, 4.42, 1.7859),  # 5
        (102.987, 6.05, None),
        (94.265, 13.67, 1.80518),
        (730.947, d8, None),
        (187.246, 17.34, 1.6968),
        (-79.649, 4.79, 1.80518),  # 10
        (-226.562, d11, None),
        (64.034, 23.0, 1.72047),
        (-82.539, 3.96, 1.8061),
        (-10637.4, 4.35, None),
        (-164.428, 3.54, 1.72825),  # 15
        (55.987, 2.62, None),
        (377.558, 19.86, 1.52542),
        (-65.259, d18, None),  # 18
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
