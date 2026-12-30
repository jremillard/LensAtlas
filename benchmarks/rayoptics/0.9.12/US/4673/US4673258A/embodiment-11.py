"""Zoom lens, 9 elements, 76.5 to 147 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14, d17
    1: (4.3, 19.772, 19.034, 36.939163),
    2: (17.34, 13.25, 12.517, 49.978559),
    3: (39.106, 2.5, 1.5, 71.749327),
}


def rows(d4, d8, d14, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (60.307, 1.8, 1.80518),  # 1
        (40.244, 1.0, None),
        (42.411, 4.5, 1.6968),
        (1330.051, d4, None),
        (-39.29, 1.4, 1.618),  # 5
        (107.215, 1.061, None),
        (-1030.577, 2.5, 1.80518),
        (-98.485, d8, None),
        (-159.213, 2.5, 1.618),
        (-44.606, 0.12, None),  # 10
        (75.214, 4.3, 1.62041),
        (-28.81, 0.7, None),
        (-27.028, 1.2, 1.84666),
        (-52.076, d14, None),
        (-139.636, 3.3, 1.80518),  # 15
        (-31.626, 1.8, 1.66892),
        (39.183, d17, None),  # 17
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
