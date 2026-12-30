"""Zoom lens, 15 elements, 72.221 to 146.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d27
    1: (3.055, 21.968, 6.31, 38.21349),
    2: (14.275, 14.466, 2.592, 38.2164),
    3: (24.715, 0.3, 6.318, 38.22285),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (65.376, 1.8, 1.80518),  # 1
        (40.25, 6.2, 1.62299),
        (217.791, 0.1, None),
        (101.646, 3.52, 1.62299),
        (-1360.521, d5, None),  # 5
        (-290.812, 2.5, 1.80518),
        (-108.018, 2.01, None),
        (-164.525, 1.0, 1.6968),
        (54.256, 2.45, None),
        (-44.956, 1.0, 1.6968),  # 10
        (32.841, 2.55, 1.80518),
        (100.338, d12, None),
        (90.734, 3.65, 1.62299),
        (-40.123, 1.0, 1.80518),
        (-72.381, d15, None),  # 15
        (24.136, 3.87, 1.51112),
        (107.365, 0.15, None),
        (28.823, 3.0, 1.51112),
        (115.031, 4.0, None),
        (0.0, 1.9, 1.71736),  # 20
        (28.17, 15.0, None),
        (52.379, 3.8, 1.56732),
        (-52.379, 2.4, None),
        (-19.037, 1.5, 1.7725),
        (230.64, 2.4, None),  # 25
        (73.097, 4.5, 1.59551),
        (-55.397, d27, None),  # 27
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
