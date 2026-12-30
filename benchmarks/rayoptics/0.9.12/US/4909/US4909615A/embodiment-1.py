"""Projection zoom lens for microfilm, 26.2 to 46 mm, F/5.4, 8 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d7, d16
    1: (0.5, 0.018, 43.3),
    2: (2.408, 5.579, 36.808),
    3: (12.533, 9.514, 30.008),
}


def rows(d6, d7, d16):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (745.1, 2.8, 1.67),  # 1
        (-88.5, 0.1, None),
        (-226.3, 1.3, 1.744),
        (17.7, 6.1, None),
        (21.9, 2.2, 1.8052),  # 5
        (32.8, d6, None),
        (0.0, d7, None),
        (27.2, 3.1, 1.5891),
        (-36.4, 0.9, 1.7006),
        (-85.9, 0.07, None),  # 10
        (18.3, 2.2, 1.72),
        (63.2, 3.4, None),
        (-58.0, 3.0, 1.7006),
        (14.6, 2.4, None),
        (171.8, 2.0, 1.744),  # 15
        (-25.4, d16, None),
        (0.0, 3.0, 1.52),  # 17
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
