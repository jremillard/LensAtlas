"""Zoom lens, 11 elements, 1 to 1.88 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d22
    1: (1.1943, 1.463793),
    2: (0.5666, 1.73232),
    3: (0.111, 2.097186),
}


def rows(d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (3.3277, 0.1357, 1.713),  # 1
        (14.5781, 0.0058, None),
        (3.1014, 0.0581, 1.713),
        (0.7204, 0.2829, None),
        (-17.4817, 0.1357, 1.589),  # 5
        (-2.1, 0.0388, None),
        (-1.8801, 0.0465, 1.7352),
        (1.4365, 0.031, None),
        (1.1545, 0.1357, 1.71736),
        (-40.589, d10, None),  # 10
        (2.3963, 0.1163, 1.62041),
        (-7.0647, 0.0047, None),
        (1.1393, 0.0969, 1.62041),
        (2.3038, 0.0058, None),
        (0.7837, 0.1744, 1.7352),  # 15
        (7.5932, 0.0388, None),
        (-3.7026, 0.0388, 1.7847),
        (0.8025, 0.093, None),
        (2.1128, 0.0388, 1.7847),
        (0.908, 0.0775, None),  # 20
        (4.3097, 0.1163, 1.65016),
        (-0.9599, d22, None),  # 22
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
