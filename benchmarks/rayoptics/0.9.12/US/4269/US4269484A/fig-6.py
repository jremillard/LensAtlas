"""Zoom lens for film cameras with 30 times range, 20 elements, 10 to 300 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d12, d16, d19, d24, d37
    1: (1.75, 38.08, 27.0, 3.64, 38.23, 32.1),
    2: (12.49, 35.49, 4.46, 28.76, 27.49, 32.1),
    3: (19.68, 32.53, 2.2, 33.97, 20.3, 32.1),
    4: (26.88, 27.35, 4.46, 36.92, 13.1, 32.1),
    5: (34.38, 14.85, 15.0, 38.87, 5.6, 32.1),
    6: (37.62, 2.22, 27.0, 39.57, 2.36, 32.1),
}


def rows(d5, d12, d16, d19, d24, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (129.83, 5.0, 1.788),  # 1
        (0.0, 0.05, None),
        (49.0, 12.5, 1.719),
        (-73.1, 2.0, 1.721),
        (65.84, d5, None),  # 5
        (150.0, 1.85, 1.62),
        (31.05, 2.85, None),
        (114.0, 1.5, 1.62),
        (26.1, 5.5, None),
        (-53.0, 6.5, 1.784),  # 10
        (-18.5, 1.0, 1.788),
        (-3076.27, d12, None),
        (-155.0, 1.5, 1.625),
        (52.0, 1.25, None),
        (91.0, 9.0, 1.696),  # 15
        (-37.39, d16, None),
        (28.9, 7.5, 1.589),
        (-62.5, 2.0, 1.62),
        (75.0, d19, None),
        (0.0, 1.35, 1.691),  # 20
        (28.75, 2.5, None),
        (-142.0, 0.85, 1.62),
        (9.4, 3.5, 1.62),
        (28.63, d24, None),
        (935.0, 2.0, 1.647),  # 25
        (28.75, 6.0, 1.623),
        (-44.6, 1.0, None),
        (0.0, 5.0, 1.568),
        (0.0, 3.3, None),
        (39.15, 7.0, 1.744),  # 30
        (248.55, 12.35, None),
        (-50.0, 13.75, 1.805),
        (50.0, 1.55, None),
        (667.0, 7.45, 1.67),
        (-38.7, 0.25, None),  # 35
        (40.0, 7.25, 1.62),
        (-194.55, d37, None),  # 37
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
