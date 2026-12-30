"""Zoom lens, 9 elements, 35.7 to 77.1 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18
    1: (25.99, 7.7, 22.522707),
    2: (15.99, 4.62, 35.571087),
    3: (0.8, 3.72, 51.60068),
}


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (28.45, 2.0, 1.744),  # 1
        (16.78, 8.36, None),
        (-193.31, 1.7, 1.744),
        (73.59, 0.15, None),
        (25.41, 3.8, 1.72825),  # 5
        (57.53, d6, None),
        (22.71, 3.2, 1.60311),
        (-88.82, 0.36, None),
        (16.93, 2.8, 1.51633),
        (55.08, 1.12, None),  # 10
        (-72.31, 2.65, 1.84666),
        (15.21, 0.88, None),
        (28.77, 3.5, 1.72825),
        (-31.59, d14, None),
        (-42.12, 2.05, 1.58347),  # 15
        (-15.99, 1.29, None),
        (-19.01, 1.0, 1.65844),
        (42.92, d18, None),  # 18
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
