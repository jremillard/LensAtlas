"""Zoom lens, 19 elements, 16 to 192 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d16, d19, d34
    1: (2.65, 72.1, 1.59, 24.10199),
    2: (46.28, 17.08, 12.98, 24.09766),
    3: (67.74, 7.01, 1.59, 24.09119),
}


def rows(d8, d16, d19, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (138.553, 13.0, 1.58913),  # 1
        (857.977, 0.2, None),
        (184.829, 3.0, 1.80518),
        (87.288, 3.5, None),
        (99.474, 13.5, 1.56873),  # 5
        (621.58, 0.2, None),
        (95.396, 10.5, 1.56873),
        (504.051, d8, None),
        (243.444, 6.0, 1.80518),
        (-80.163, 1.8, 1.6935),  # 10
        (37.603, 4.2, None),
        (-241.36, 3.8, 1.80518),
        (-62.447, 1.2, 1.6935),
        (65.878, 4.5, None),
        (-37.701, 1.2, 1.62041),  # 15
        (309.752, d16, None),
        (-36.678, 0.8, 1.55963),
        (35.175, 2.4, 1.54814),
        (-198.614, d19, None),
        (194.216, 2.8, 1.51633),  # 20
        (-62.779, 0.2, None),
        (77.005, 2.5, 1.51633),
        (-218.172, 0.061, None),
        (171.27, 2.5, 1.51633),
        (-346.014, 0.2, None),  # 25
        (26.364, 11.0, 1.51454),
        (-28.399, 1.8, 1.7552),
        (-122.545, 10.8, None),
        (97.359, 1.8, 1.7552),
        (16.704, 9.5, None),  # 30
        (68.984, 3.5, 1.54814),
        (-383.822, 0.2, None),
        (27.419, 4.5, 1.54814),
        (-119.733, d34, None),  # 34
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
