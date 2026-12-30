"""Zoom lens, 17 elements, 490 to 102 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d28
    1: (92.969, 4.271, 2.5, 109.129776),
    2: (57.958, 28.971, 12.811, 109.130622),
    3: (2.935, 94.372, 2.433, 109.129813),
}


def rows(d5, d10, d13, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (185.134, 5.0, 1.61765),  # 1
        (-1027.221, 0.15, None),
        (152.26, 3.0, 1.74),
        (64.971, 8.5, 1.6228),
        (373.811, d5, None),  # 5
        (532.229, 2.0, 1.6779),
        (63.143, 6.0, None),
        (-73.518, 2.0, 1.6583),
        (46.824, 4.0, 1.76182),
        (305.795, d10, None),  # 10
        (-92.887, 1.8, 1.72),
        (122.196, 2.2, 1.76182),
        (-1278.02, d13, None),
        (147.096, 1.2, 1.80518),
        (60.373, 5.0, 1.48749),  # 15
        (-47.537, 1.637, None),
        (72.377, 4.0, 1.48749),
        (-79.035, 2.0, None),
        (-34.093, 4.0, 1.811),
        (45.287, 4.0, 1.58144),  # 20
        (-302.089, 0.368, None),
        (112.649, 6.0, 1.51763),
        (-32.71, 63.5, None),
        (37.713, 3.676, 1.58913),
        (32.229, 6.618, None),  # 25
        (56.232, 2.206, 1.74),
        (-5534.644, 1.838, 1.8075),
        (40.904, d28, None),  # 28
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
