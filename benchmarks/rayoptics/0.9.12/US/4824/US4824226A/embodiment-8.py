"""Zoom lens, 16 elements, 10.3 to 58.2 mm, f/1.65 to 2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.51  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0, 20.064, 5.203, 11.77441),
    2: (12.804, 7.229, 6.234, 11.77392),
    3: (20.167, 4.6, 1.5, 11.77526),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (111.20366, 1.3, 1.80518),  # 1
        (34.69813, 4.8, 1.5168),
        (-69.93388, 0.1, None),
        (26.52133, 3.0, 1.713),
        (96.1949, d5, None),  # 5
        (202.84511, 0.9, 1.7725),
        (12.78211, 2.6, None),
        (-15.66182, 0.8, 1.713),
        (14.53013, 2.8, 1.80518),
        (-63.86742, d10, None),  # 10
        (-24.06913, 0.9, 1.80518),
        (-566.25558, d12, None),
        (377.60215, 3.0, 1.67),
        (-25.74103, 0.1, None),
        (39.8031, 3.0, 1.691),  # 15
        (-87.87264, 0.2, None),
        (0.0, 5.0, 1.5168),
        (0.0, 1.5, None),
        (0.0, 2.5, None),
        (27.75761, 2.8, 1.713),  # 20
        (69.57175, 2.1, None),
        (-22.49059, 0.8, 1.80518),
        (-275.59825, 7.7, None),
        (259.9712, 3.0, 1.713),
        (-27.86643, 0.29, None),  # 25
        (28.93603, 0.95, 1.80518),
        (13.76125, 3.19, None),
        (18.41933, 3.3, 1.72),
        (-137.38927, 4.0, None),
        (0.0, 5.5, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
