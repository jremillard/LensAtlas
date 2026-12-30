"""Zoom lens, 15 elements, 35.9 to 145 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d28
    1: (0.8, 22.433, 11.0, 52.93503),
    2: (16.796, 11.598, 5.839, 68.93302),
    3: (31.265, 1.0, 1.968, 83.40699),
}


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (148.29, 2.0, 1.80518),  # 1
        (54.945, 7.0, 1.618),
        (7330.3, 0.15, None),
        (57.5, 5.0, 1.7725),
        (270.33, d5, None),  # 5
        (144.209, 1.2, 1.7725),
        (17.446, 5.8, None),
        (-82.399, 2.8, 1.80518),
        (-28.571, 1.1, 1.7725),
        (71.18, 0.1, None),  # 10
        (31.16, 2.2, 1.80518),
        (105.637, 2.9, None),
        (-29.791, 1.1, 1.5168),
        (-59.361, d14, None),
        (73.655, 2.5, 1.52133),  # 15
        (-74.723, 0.142, None),
        (46.59, 3.5, 1.5168),
        (-53.564, 0.4, None),
        (-44.323, 1.2, 1.80518),
        (-578.288, d20, None),  # 20
        (28.336, 4.889, 1.58267),
        (-78.124, 5.64, None),
        (-46.293, 2.637, 1.834),
        (27.351, 2.142, None),
        (11270.14, 3.052, 1.5168),  # 25
        (-30.077, 0.142, None),
        (51.849, 3.0, 1.5168),
        (-688.861, d28, None),  # 28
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
