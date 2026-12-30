"""Zoom lens, 10 elements, 82.7 to 193.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d17
    1: (8.26, 53.4, 70.06552),
    2: (22.7, 28.5, 69.99117),
    3: (29.6, 0.687, 69.84159),
}


def rows(d5, d10, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (66.44, 3.0, 1.785),  # 1
        (43.22, 8.1, 1.517),
        (203.2, 0.1, None),
        (80.51, 6.0, 1.517),
        (-580.67, d5, None),  # 5
        (114.92, 2.0, 1.773),
        (58.85, 3.02, None),
        (-78.6, 2.0, 1.743),
        (23.35, 5.05, 1.805),
        (66.13, d10, None),  # 10
        (29.27, 8.5, 1.569),
        (-27.35, 1.5, 1.785),
        (-205.3, 15.4, None),
        (225.27, 3.6, 1.805),
        (-36.08, 4.93, None),  # 15
        (-21.59, 1.5, 1.699),
        (-313.89, d17, None),  # 17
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
