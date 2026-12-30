"""Zoom lens, 16 elements, 1 to 7.609 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d34
    1: (0.246, 4.77, 0.33, 1.215208),
    2: (3.449, 1.168, 0.73, 1.216825),
    3: (4.61, 0.406, 0.33, 1.225646),
}


def rows(d6, d11, d14, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (14.306, 0.364, 1.80518),  # 1
        (6.179, 0.409, None),
        (6.639, 1.43, 1.60311),
        (-15.984, 0.013, None),
        (5.119, 0.689, 1.60311),  # 5
        (10.986, d6, None),
        (6.339, 0.13, 1.744),
        (1.766, 0.604, None),
        (-2.332, 0.13, 1.65844),
        (2.332, 0.429, 1.80518),  # 10
        (-206.861, d11, None),
        (-2.838, 0.117, 1.6935),
        (10.546, 0.195, 1.80518),
        (-79.901, d14, None),
        (-19.296, 0.26, 1.60311),  # 15
        (-4.609, 0.013, None),
        (6.787, 0.364, 1.60311),
        (-6.787, 0.13, None),
        (0.0, 1.43, 1.51633),
        (0.0, 0.806, None),  # 20
        (3.599, 0.399, 1.60311),
        (349.688, 0.024, None),
        (4.403, 0.411, 1.60311),
        (-17.035, 0.11, None),
        (-4.185, 0.13, 1.80518),  # 25
        (7.739, 1.434, None),
        (9.492, 0.444, 1.6485),
        (-2.812, 0.019, None),
        (3.441, 0.38, 1.63636),
        (-5.82, 0.052, None),  # 30
        (-3.074, 0.13, 1.80518),
        (11.022, 0.087, None),
        (0.0, 0.884, 1.63854),
        (0.0, d34, None),  # 34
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
