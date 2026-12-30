"""Zoom lens, 12 elements, 72.45 to 193 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d21
    1: (1.539, 33.258, 37.242082),
    2: (16.115, 18.682, 51.643262),
    3: (29.697, 5.1, 68.299126),
}


def rows(d3, d8, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (83.619, 2.3, 1.80518),  # 1
        (44.971, 9.0, 1.62374),
        (-328.662, d3, None),
        (212.498, 5.01, 1.7552),
        (-35.776, 1.5, 1.66672),  # 5
        (51.473, 5.44, None),
        (-40.46, 1.3, 1.7725),
        (-586.527, d8, None),
        (108.182, 8.0, 1.67003),
        (-27.48, 1.5, 1.7847),  # 10
        (-94.106, 0.1, None),
        (33.462, 6.51, 1.51633),
        (-154.544, 1.44, None),
        (-139.853, 1.96, 1.7725),
        (477.511, 31.53, None),  # 15
        (242.882, 2.82, 1.69895),
        (-129.338, 6.27, None),
        (-22.322, 1.2, 1.7725),
        (-88.565, 0.1, None),
        (104.48, 4.07, 1.7495),  # 20
        (-417.921, d21, None),  # 21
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
