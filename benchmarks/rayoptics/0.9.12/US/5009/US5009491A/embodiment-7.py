"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.54 to 2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d21
    1: (36.387, 0.833, 0.1568431),
    2: (17.922, 5.657, 0.156456),
    3: (2.0, 17.6, 0.1566773),
}


def rows(d3, d8, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-78.803, 1.3, 1.6935),  # 1
        (16.497, 2.8, 1.80518),
        (30.436, d3, None),
        (833.576, 1.0, 1.80518),
        (23.464, 3.3, 1.6935),  # 5
        (-42.003, 0.1, None),
        (25.772, 2.6, 1.6935),
        (-107.21, d8, None),
        (0.0, 5.0, 1.5168),
        (0.0, 1.2, None),  # 10
        (0.0, 1.3, None),
        (7.395, 2.1, 1.805),
        (9.984, 1.05, None),
        (97.691, 1.8, 1.7569),
        (6.697, 2.2, None),  # 15
        (-27.325, 1.5, 1.6935),
        (-14.405, 0.1, None),
        (20.645, 2.3, 1.6935),
        (-30.974, 2.0, None),
        (0.0, 8.5, 1.45851),  # 20
        (0.0, d21, None),  # 21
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
