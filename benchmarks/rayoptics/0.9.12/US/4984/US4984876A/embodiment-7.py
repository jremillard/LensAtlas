"""Zoom lens, 8 elements, 19.7 to 10.2 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (11.414, 3.1, 1.179022),
    2: (6.279, 9.601, 1.178954),
    3: (1.0, 13.062, 1.178847),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (27.778, 1.4, 1.84666),  # 1
        (18.868, 1.2, None),
        (22.955, 4.2, 1.713),
        (-100.876, d4, None),
        (-82.74, 1.0, 1.713),  # 5
        (9.729, 1.7, None),
        (9.737, 2.5, 1.84666),
        (11.429, d8, None),
        (0.0, 1.5, None),
        (10.873, 3.9, 1.78831),  # 10
        (-35.301, 2.6, None),
        (-10.552, 4.7, 1.84666),
        (14.41, 0.9, None),
        (106.55, 3.3, 1.7725),
        (-12.358, 0.1, None),  # 15
        (12.235, 3.9, 1.7725),
        (123.957, 2.0, None),
        (0.0, 8.6, 1.5168),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
