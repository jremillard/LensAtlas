"""Zoom lens, 7 elements, 10.23 to 24.5 mm, f/2.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (22.483, 0.011, 14.08787),
    2: (12.076, 3.508, 14.08938),
    3: (1.9, 11.699, 14.09166),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.758, 1.2, 1.713),  # 1
        (8.825, 3.1, None),
        (60.676, 1.2, 1.713),
        (14.5, 1.0, None),
        (11.292, 2.4, 1.7552),  # 5
        (19.099, d6, None),
        (0.0, 1.2, None),
        (11.12, 3.0, 1.78831),
        (-32.933, 1.6, None),
        (-12.604, 2.7, 1.7552),  # 10
        (10.414, 1.2, None),
        (23.174, 2.9, 1.781),
        (-13.628, d13, None),
        (0.0, 7.6, 1.5168),
        (0.0, d15, None),  # 15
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
