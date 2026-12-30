"""Telephoto lens, 13 elements, 195 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16, d23
    1: (1e10, 2.2542, 14.6713, 58.396342),
    2: (1681.4, 11.4112, 5.5143, 58.673842),
}


def rows(d10, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (149.264, 14.5, 1.44679),  # 1
        (-521.402, 0.3, None),
        (100.946, 19.0, 1.49782),
        (-521.111, 4.0, 1.80411),
        (206.174, 0.3, None),  # 5
        (75.0, 13.0, 1.44679),
        (224.616, 20.5, None),
        (78.529, 3.0, 1.7481),
        (34.031, 16.0, 1.49782),
        (157.98, d10, None),  # 10
        (1149.808, 5.5, 1.65844),
        (-93.571, 3.0, 1.48749),
        (46.808, 8.0, None),
        (-106.788, 4.0, 1.80518),
        (-63.094, 2.5, 1.6172),  # 15
        (55.618, d16, None),
        (0.0, 1.2, None),
        (105.988, 5.0, 1.6968),
        (-99.126, 2.5, None),
        (-53.922, 3.0, 1.75692),  # 20
        (-149.832, 5.0, None),
        (214.832, 5.0, 1.64),
        (-74.855, d23, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
