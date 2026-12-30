"""Zoom lens, 15 elements, 292.5 to 102.5 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d26
    1: (45.949, 1.35, 13.0, 76.608376),
    2: (29.329, 28.644, 2.325, 76.610892),
    3: (2.5, 44.008, 13.791, 76.610607),
}


def rows(d5, d10, d13, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (92.527, 5.7, 1.48749),  # 1
        (-381.033, 0.15, None),
        (93.089, 6.3, 1.48749),
        (-1001.161, 2.3, 1.80518),
        (216.492, d5, None),  # 5
        (1517.358, 4.0, 1.80518),
        (-54.061, 1.4, 1.60311),
        (60.071, 4.0, None),
        (-50.01, 1.4, 1.713),
        (140.251, d10, None),  # 10
        (175.853, 5.0, 1.58913),
        (-29.412, 1.3, 1.8075),
        (-58.937, d13, None),
        (119.485, 4.639, 1.48749),
        (-86.617, 0.5, None),  # 15
        (-184.191, 1.2, 1.74),
        (316.456, 0.534, None),
        (72.721, 4.028, 1.48749),
        (-185.759, 27.986, None),
        (-77.742, 1.0, 1.671),  # 20
        (32.792, 2.6, 1.65446),
        (61.429, 26.014, None),
        (-1183.263, 3.5, 1.62135),
        (-120.007, 1.2, None),
        (207.084, 3.5, 1.5168),  # 25
        (-214.656, d26, None),  # 26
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
