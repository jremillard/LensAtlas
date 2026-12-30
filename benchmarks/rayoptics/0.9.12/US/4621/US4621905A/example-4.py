"""Zoom lens, 14 elements, 1 to 5.7 mm, f/1.25 to 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1736, 2.4778, 0.3333, 0.760076),
    2: (1.847, 0.5955, 0.5423, 0.759002),
    3: (2.5424, 0.295, 0.1474, 0.75633),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.245, 0.22, 1.80518),  # 1
        (4.488, 0.88, 1.60311),
        (-11.11, 0.02, None),
        (3.482, 0.49, 1.6968),
        (10.5, d5, None),  # 5
        (9.849, 0.11, 1.7725),
        (1.532, 0.42, None),
        (-1.924, 0.11, 1.735),
        (1.925, 0.35, 1.84666),
        (-34.795, d10, None),  # 10
        (-2.392, 0.11, 1.6968),
        (-30.443, d12, None),
        (9.794, 0.48, 1.713),
        (-2.514, 0.34, None),
        (0.0, 0.22, None),  # 15
        (5.844, 0.33, 1.6968),
        (-8.457, 0.24, None),
        (-2.141, 0.13, 1.84666),
        (-4.49, 0.02, None),
        (2.059, 0.43, 1.6968),  # 20
        (10.866, 0.94, None),
        (2.706, 0.11, 1.84666),
        (1.167, 0.33, None),
        (-5.443, 0.28, 1.51633),
        (-2.351, 0.02, None),  # 25
        (1.48, 0.47, 1.62299),
        (-22.532, 0.22, None),
        (0.0, 0.58, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
