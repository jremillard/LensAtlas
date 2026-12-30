"""Zoom lens for a copying machine, 6 elements, 324.29 to 343.94 mm, f/11.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d9, d13
    1: (12.114, 6.516, 7.207, 11.423, 746.0986),
    2: (10.38, 8.25, 8.25, 10.38, 626.863),
    3: (11.678, 6.952, 8.676, 9.954, 563.7474),
    4: (14.503, 4.127, 6.88, 11.75, 467.9525),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (115.27, 10.908, 1.60311),  # 1
        (190.225, 23.213, None),
        (-140.585, 3.527, 1.61659),
        (241.266, d4, None),
        (-908.396, 7.771, 1.785),  # 5
        (-118.585, d6, None),
        (0.0, d7, None),
        (118.585, 7.771, 1.785),
        (908.396, d9, None),
        (-241.266, 3.527, 1.61659),  # 10
        (140.585, 23.213, None),
        (-190.225, 10.908, 1.60311),
        (-115.27, d13, None),  # 13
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
