"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (10.007, 2.7, 1.5, 1.5, 0.371236),
    2: (5.129, 7.57, 1.274, 1.726, 0.373421),
    3: (1.0, 11.7, 1.489, 1.511, 0.372817),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.189, 1.2, 1.80518),  # 1
        (15.504, 1.2, None),
        (18.067, 3.9, 1.713),
        (-91.379, d4, None),
        (-51.627, 0.9, 1.713),  # 5
        (8.454, 1.6, None),
        (8.991, 2.2, 1.84666),
        (11.387, d8, None),
        (0.0, d9, None),
        (-77.501, 2.0, 1.7725),  # 10
        (-15.466, 0.1, None),
        (8.071, 2.7, 1.7725),
        (-100.462, 0.4, None),
        (-28.78, 3.2, 1.80518),
        (6.382, 1.05, None),  # 15
        (16.154, 2.7, 1.78831),
        (-17.88, d17, None),
        (0.0, 8.5, 1.5168),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
