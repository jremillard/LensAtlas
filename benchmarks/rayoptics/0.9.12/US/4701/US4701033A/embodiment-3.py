"""Zoom lens, 11 elements, 39 to 62 mm, f/3.6 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d15, d20
    1: (2.5, 7.004, 11.196, 4.901326),
    2: (8.669, 4.945, 5.655, 12.50394),
    3: (15.408, 3.0, 1.0, 19.106355),
}


def rows(d4, d7, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (25.284, 1.5, 1.84666),  # 1
        (18.667, 1.5, None),
        (18.911, 7.5, 1.6968),
        (51.664, d4, None),
        (-44.048, 1.3, 1.7725),  # 5
        (23.246, 2.0, 1.75),
        (78.478, d7, None),
        (33.071, 1.916, 1.7725),
        (-48.94, 0.5, None),
        (18.415, 2.1, 1.713),  # 10
        (153.058, 0.5, None),
        (-57.13, 1.788, 1.80518),
        (18.633, 2.156, None),
        (190.658, 3.115, 1.67339),
        (-29.187, d15, None),  # 15
        (-61.755, 3.0, 1.54072),
        (-26.133, 2.5, 1.7725),
        (-60.541, 2.5, None),
        (-24.613, 2.5, 1.7725),
        (-69.265, d20, None),  # 20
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
