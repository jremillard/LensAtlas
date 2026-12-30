"""Zoom lens, 16 elements, 28.806 to 132.342 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17, d31
    1: (1.2, 18.58, 17.82, 37.419757),
    2: (15.42, 11.54, 10.03, 49.573678),
    3: (34.47, 5.36, 2.54, 63.238208),
    4: (44.58, 3.2, 0.8, 57.701081),
}


def rows(d6, d13, d17, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (505.7, 2.0, 1.80518),  # 1
        (69.12, 1.88, None),
        (71.4, 9.84, 1.72916),
        (-444.818, 0.15, None),
        (66.3, 5.69, 1.883),  # 5
        (175.741, d6, None),
        (184.399, 1.2, 1.883),
        (18.24, 5.7, None),
        (-119.28, 1.3, 1.816),
        (57.091, 0.1, None),  # 10
        (28.002, 7.41, 1.7552),
        (-28.002, 1.2, 1.816),
        (75.0, d13, None),
        (26.47, 2.0, 1.7552),
        (22.339, 2.0, None),  # 15
        (33.299, 3.3, 1.7725),
        (154.4, d17, None),
        (31.12, 4.5, 1.618),
        (-206.849, 2.22, None),
        (-32.889, 1.2, 1.80518),  # 20
        (-181.168, 0.2, None),
        (32.889, 9.39, 1.62041),
        (-52.5, 0.3, None),
        (260.0, 1.3, 1.83481),
        (24.157, 2.3, None),  # 25
        (35.862, 4.84, 1.48749),
        (-61.411, 0.2, None),
        (104.599, 5.06, 1.6668),
        (-36.8, 3.21, None),
        (-19.38, 1.3, 1.883),  # 30
        (-88.2, d31, None),  # 31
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
