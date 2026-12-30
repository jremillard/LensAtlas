"""Zoom lens, 11 elements, 1 to 1.458 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (1.1889, 0.0378, 1.530042),
    2: (0.4151, 0.0901, 1.933164),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2.4225, 0.0816, 1.713),  # 1
        (1.1551, 0.4082, None),
        (-33.2515, 0.2041, 1.80518),
        (-2.6202, 0.0612, 1.50137),
        (1.4239, d5, None),  # 5
        (2.6396, 0.4412, 1.68893),
        (0.9257, 0.3633, 1.6516),
        (-1.8282, 0.0041, None),
        (1.4003, 0.0657, 1.72342),
        (0.6641, d10, None),  # 10
        (0.6873, 0.1102, 1.7859),
        (6.3436, 0.1224, None),
        (-0.814, 0.0506, 1.72),
        (0.7542, 0.26, 1.66998),
        (-0.8544, 0.0531, None),  # 15
        (2.1073, 0.0612, 1.78472),
        (0.8296, 0.0694, None),
        (-6.8119, 0.0816, 1.58913),
        (-1.0722, d19, None),  # 19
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
