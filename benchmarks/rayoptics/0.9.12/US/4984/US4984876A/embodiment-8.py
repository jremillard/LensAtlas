"""Zoom lens, 8 elements, 21.7 to 11.2 mm, f/1.72 to 1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.56  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (12.879, 3.3, 2.346402),
    2: (6.587, 9.815, 2.346197),
    3: (1.0, 12.801, 2.346085),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (27.778, 1.4, 1.84666),  # 1
        (19.455, 1.5, None),
        (25.369, 3.8, 1.6968),
        (-92.901, d4, None),
        (-69.237, 1.1, 1.6968),  # 5
        (10.184, 1.9, None),
        (10.012, 2.3, 1.84666),
        (11.66, d8, None),
        (0.0, 1.5, None),
        (11.651, 4.3, 1.7725),  # 10
        (-34.395, 3.2, None),
        (-10.2, 6.5, 1.84666),
        (16.579, 0.8, None),
        (86.928, 3.3, 1.7725),
        (-13.784, 0.1, None),  # 15
        (12.794, 3.9, 1.7725),
        (154.764, 2.0, None),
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
