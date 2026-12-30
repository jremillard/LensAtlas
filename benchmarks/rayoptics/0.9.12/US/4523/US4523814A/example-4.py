"""Zoom lens, 14 elements, 28.792 to 131.983 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d16, d26
    1: (1.197, 17.381, 17.059, 40.864828),
    2: (14.609, 11.386, 10.276, 51.455655),
    3: (28.195, 5.101, 3.007, 66.864833),
    4: (36.892, 3.197, 0.794, 57.390183),
}


def rows(d5, d12, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (257.656, 2.0, 1.84666),  # 1
        (63.576, 9.1, 1.72916),
        (-555.009, 0.15, None),
        (57.585, 5.8, 1.883),
        (158.336, d5, None),  # 5
        (194.661, 1.2, 1.883),
        (17.157, 5.96, None),
        (-111.536, 1.3, 1.883),
        (59.238, 0.1, None),
        (26.088, 7.41, 1.7847),  # 10
        (-20.752, 1.2, 1.883),
        (66.129, d12, None),
        (27.122, 1.5, 1.84666),
        (24.218, 2.0, None),
        (38.908, 2.8, 1.618),  # 15
        (-278.161, d16, None),
        (29.183, 6.95, 1.804),
        (-72.819, 1.6, None),
        (-38.303, 13.22, 1.80518),
        (38.079, 2.2, None),  # 20
        (137.72, 3.23, 1.48749),
        (-35.268, 0.2, None),
        (80.076, 5.8, 1.60342),
        (-23.995, 2.46, None),
        (-19.152, 1.3, 1.883),  # 25
        (-60.514, d26, None),  # 26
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
