"""Zoom lens, 10 elements, 24.5 to 47 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (26.678, 40.27896),
    2: (0.5, 60.33037),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (138.914, 4.311, 1.723),  # 1
        (-4499.984, 0.2, None),
        (81.344, 3.494, 1.743),
        (19.449, 9.955, None),
        (243.411, 2.5, 1.62),  # 5
        (28.774, 4.278, None),
        (28.163, 4.0, 1.757),
        (59.412, d8, None),
        (70.251, 4.0, 1.582),
        (405.396, 1.0, None),  # 10
        (48.48, 2.5, 1.757),
        (15.07, 3.4, 1.584),
        (-385.591, 1.7, None),
        (19.361, 3.5, 1.593),
        (194.059, 1.814, None),  # 15
        (872.546, 6.633, 1.785),
        (19.239, 2.922, None),
        (132.125, 2.193, 1.804),
        (-36.867, d19, None),  # 19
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
