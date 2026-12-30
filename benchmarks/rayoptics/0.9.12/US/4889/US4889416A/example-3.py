"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (18.528, 14.46045),
    2: (2.645, 20.84233),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (40.651, 1.5, 1.7725),  # 1
        (16.057, 4.862, None),
        (18.37, 2.147, 1.7552),
        (32.299, 1.424, None),
        (-105.48, 2.3, 1.6779),  # 5
        (82.414, d6, None),
        (298.418, 1.5, 1.7552),
        (45.133, 2.873, 1.6779),
        (-47.348, 0.368, None),
        (30.481, 2.133, 1.744),  # 10
        (73.788, 0.2, None),
        (14.313, 5.444, 1.713),
        (70.262, 1.774, None),
        (341.054, 1.4, 1.80518),
        (13.841, 1.412, None),  # 15
        (24.283, 1.4, 1.7552),
        (12.1, 3.603, None),
        (20.8, 5.666, 1.8061),
        (-31.543, 0.635, None),
        (-18.071, 2.0, 1.62004),  # 20
        (-31.909, d21, None),  # 21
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
print(json.dumps(out))
