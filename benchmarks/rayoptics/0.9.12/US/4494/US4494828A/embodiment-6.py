"""Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23
    1: (0.8, 20.35, 10.761, 34.47294),
    2: (6.88, 9.796, 9.061, 46.72492),
    3: (14.837, 2.0, 7.961, 55.61954),
}


def rows(d5, d14, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (111.111, 1.7, 1.80518),  # 1
        (44.444, 7.5, 1.6968),
        (302.938, 0.1, None),
        (43.716, 4.7, 1.6968),
        (179.572, d5, None),  # 5
        (116.172, 2.5, 1.80518),
        (-181.818, 1.3, 1.744),
        (16.378, 6.0, None),
        (-210.939, 1.0, 1.6968),
        (38.27, 0.1, None),  # 10
        (24.705, 3.8, 1.80518),
        (168.276, 2.0, None),
        (-34.0, 1.0, 1.6968),
        (-140.06, d14, None),
        (1453.91, 2.5, 1.62135),  # 15
        (-35.438, 0.1, None),
        (17.778, 6.5, 1.51602),
        (-23.168, 2.0, 1.80741),
        (57.326, d19, None),
        (2753.303, 4.0, 1.7106),  # 20
        (-23.278, 5.8, None),
        (-14.394, 1.5, 1.8075),
        (-25.06, d23, None),  # 23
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
