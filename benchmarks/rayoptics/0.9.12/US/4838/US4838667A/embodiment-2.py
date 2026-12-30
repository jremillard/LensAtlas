"""Projection zoom lens for microfilm, 37.1 to 46 mm, 8 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15
    1: (8.5, 16.5),
    2: (12.227, 9.28),
    3: (15.975, 3.447),
}


def rows(d10, d15):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, None),  # 1
        (28.414, 2.5, 1.7545),
        (-329.436, 2.8, None),
        (-20.906, 2.95, 1.683),
        (35.6, 3.7, None),  # 5
        (292.812, 3.0, 1.6968),
        (-20.642, 0.4, None),
        (69.948, 1.0, 1.67339),
        (21.906, 3.2, 1.60311),
        (-77.765, d10, None),  # 10
        (-24.486, 2.6, 1.80518),
        (-20.163, 5.8, None),
        (-19.926, 1.25, 1.72),
        (32.432, 2.7, 1.66608),
        (-108.543, d15, None),  # 15
        (0.0, 3.0, 1.5),  # 16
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
out["image_1"] = None  # this program cannot calculate it
out["image_2"] = None  # this program cannot calculate it
out["image_3"] = None  # this program cannot calculate it
print(json.dumps(out))
