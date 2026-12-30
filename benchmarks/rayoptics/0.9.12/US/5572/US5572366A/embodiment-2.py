"""Reproduction lens, 8 elements, 263.86 to 233.36 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d15, d17
    1: (2.0, 3.78, 495.8415),
    2: (12.9, 19.04, 653.6862),
    3: (19.09, 12.84, 315.8829),
}


def rows(d2, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-107.346, 2.8, 1.51825),  # 1
        (-272.652, d2, None),
        (81.197, 10.16, 1.66152),
        (-161.842, 8.28, None),
        (-129.898, 2.52, 1.63004),  # 5
        (64.386, 3.66, None),
        (112.975, 3.28, 1.72794),
        (0.0, 1.0, None),
        (0.0, 1.0, None),
        (0.0, 3.28, 1.72794),  # 10
        (-112.975, 3.66, None),
        (-64.386, 2.52, 1.63004),
        (129.898, 8.28, None),
        (161.842, 10.16, 1.66152),
        (-81.197, d15, None),  # 15
        (272.652, 2.8, 1.51825),
        (107.346, d17, None),  # 17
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
