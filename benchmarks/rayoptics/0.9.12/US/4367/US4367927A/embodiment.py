"""Zoom lens, 9 elements, 1 to 1.925 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d19
    1: (0.722, 0.655, 1.164148),
    2: (0.183, 0.454, 1.397163),
    3: (0.042, 0.052, 1.726362),
}


def rows(d6, d7, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (1.865, 0.05, 1.6583),  # 1
        (0.701, 0.361, None),
        (-5.148, 0.056, 1.7725),
        (1.741, 0.005, None),
        (1.139, 0.183, 1.66998),  # 5
        (-8.879, d6, None),
        (0.0, d7, None),
        (2.234, 0.083, 1.6516),
        (-5.963, 0.004, None),
        (1.035, 0.083, 1.618),  # 10
        (5.723, 0.056, None),
        (0.0, 0.014, None),
        (0.736, 0.167, 1.58913),
        (-1.598, 0.042, 1.5927),
        (0.807, 0.139, None),  # 15
        (-2.193, 0.042, 1.7495),
        (0.674, 0.072, None),
        (2.81, 0.083, 1.60342),
        (-0.8522, d19, None),  # 19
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
