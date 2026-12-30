"""Compact camera zoom, 40 to 60 mm, F/4.5, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (0.94, 25.17, 5.09799),
    2: (10.7, 11.09, 19.172892),
}


def rows(d3, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (26.02, 6.61, 1.755),  # 1
        (-188.79, 0.88, 1.84666),
        (113.33, d3, None),
        (-46.03, 1.49, 1.7552),
        (409.48, 1.36, None),  # 5
        (-19.36, 5.1, 1.7725),
        (-20.98, 1.98, None),
        (43.71, 2.22, 1.6935),
        (-74.73, d9, None),
        (-16.442, 1.2, 1.7725),  # 10
        (-39.541, d11, None),  # 11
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
print(json.dumps(out))
