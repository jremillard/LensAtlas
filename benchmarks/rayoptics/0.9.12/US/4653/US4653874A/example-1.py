"""Zoom lens, 14 elements, 1 to 5.95 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13, d30
    1: (0.145, 2.877, 0.296, 0.066717),
    2: (2.013, 0.74, 0.564, 0.068599),
    3: (2.812, 0.256, 0.249, 0.071926),
}


def rows(d6, d11, d13, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (6.818, 0.74, 1.6968),  # 1
        (-10.748, 0.13, None),
        (-9.585, 0.26, 1.84666),
        (70.157, 0.01, None),
        (4.587, 0.52, 1.60311),  # 5
        (30.982, d6, None),
        (5.469, 0.1, 1.7725),
        (1.455, 0.43, None),
        (-1.686, 0.09, 1.6968),
        (2.542, 0.27, 1.84666),  # 10
        (-23.551, d11, None),
        (-2.373, 0.09, 1.6968),
        (-33.501, d13, None),
        (0.0, 0.09, None),
        (9.23, 0.44, 1.63854),  # 15
        (-1.961, 0.09, None),
        (2.774, 0.35, 1.60311),
        (-7.043, 0.18, None),
        (-2.216, 0.11, 1.7552),
        (16.712, 0.01, None),  # 20
        (1.872, 0.43, 1.60311),
        (-46.772, 1.47, None),
        (-29.353, 0.13, 1.51633),
        (-3.739, 0.01, None),
        (1.791, 0.24, 1.60311),  # 25
        (14.077, 0.17, None),
        (-1.175, 0.09, 1.80518),
        (-2.544, 0.17, None),
        (0.0, 0.52, 1.51633),
        (0.0, d30, None),  # 30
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
