"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.2 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1269, 2.088, 0.313, 0.582254),
    2: (2.067, 0.34, 0.121, 0.583995),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (6.759, 0.129, 1.80518),  # 1
        (3.266, 0.688, 1.51633),
        (-13.961, 0.016, None),
        (2.894, 0.494, 1.60311),
        (16.367, d5, None),  # 5
        (7.739, 0.086, 1.6968),
        (1.253, 0.371, None),
        (-1.61, 0.086, 1.6968),
        (1.611, 0.311, 1.84666),
        (15.414, d10, None),  # 10
        (-2.964, 0.086, 1.713),
        (-52.75, d12, None),
        (23.333, 0.473, 1.6968),
        (-2.152, 0.107, None),
        (0.0, 0.215, None),  # 15
        (3.64, 0.387, 1.65844),
        (-7.611, 0.178, None),
        (-2.456, 0.107, 1.80518),
        (-10.777, 0.016, None),
        (2.975, 0.301, 1.60311),  # 20
        (35.225, 1.369, None),
        (4.946, 0.086, 1.80518),
        (1.789, 0.132, None),
        (5.75, 0.333, 1.51633),
        (-2.308, 0.016, None),  # 25
        (2.092, 0.311, 1.51633),
        (-12.77, 0.43, None),
        (0.0, 0.591, 1.51633),
        (0.0, d29, None),  # 29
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
