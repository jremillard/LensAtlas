"""Zoom lens, 6 elements, 15.3 to 29.6 mm, f/2.86 to 4.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.76  # no value depends on it

POSITIONS = {  # d4, d5, d11, d13
    1: (10.07, 11.234, 0.01, 12.73591),
    2: (5.504, 8.664, 2.58, 12.73618),
    3: (2.3, 1.3, 9.944, 12.73641),
}


def rows(d4, d5, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (47.867, 1.6, 1.7725),  # 1
        (10.473, 2.6, None),
        (11.618, 2.8, 1.80518),
        (15.479, d4, None),
        (0.0, d5, None),  # 5
        (13.06, 3.5, 1.781),
        (-27.744, 1.9, None),
        (-12.825, 2.8, 1.7552),
        (13.053, 1.4, None),
        (32.512, 3.1, 1.7725),  # 10
        (-15.311, d11, None),
        (0.0, 15.168, 1.5168),
        (0.0, d13, None),  # 13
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
