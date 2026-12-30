"""Reproduction lens, 8 elements, 82.6 to 81.45 mm, f/5.21 to 5.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.236, 49.6698),
    2: (10.169, 48.40382),
    3: (8.11, 47.23039),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (91.414, 5.0, 1.67003),  # 1
        (1072.816, 0.475, None),
        (25.215, 8.418, 1.72916),
        (42.346, 3.708, 1.72825),
        (19.441, 24.339, None),  # 5
        (-15.057, 2.0, 1.64769),
        (-41.046, 4.422, 1.744),
        (-19.603, 0.1, None),
        (1727.175, 4.0, 1.58313),
        (-65.135, d10, None),  # 10
        (-216.331, 2.5, 1.76182),
        (89.267, 2.784, None),
        (99.749, 7.0, 1.7495),
        (-99.749, d14, None),  # 14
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
