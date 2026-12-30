"""Zoom lens, 14 elements, 36.01 to 102 mm, f/4.1 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d22, d26
    1: (1.15, 16.49, 8.472, 37.76965),
    2: (5.081, 9.578, 12.45, 42.11117),
    3: (12.832, 3.435, 14.935, 48.33664),
    4: (17.215, 2.5, 9.0, 57.14269),
}


def rows(d5, d11, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (46.441, 1.9, 1.80518),  # 1
        (29.89, 6.615, 1.62041),
        (76.291, 0.1, None),
        (37.837, 5.086, 1.60311),
        (207.595, d5, None),  # 5
        (63.413, 1.2, 1.7725),
        (15.586, 4.478, None),
        (-39.259, 1.1, 1.7725),
        (20.976, 3.073, None),
        (28.299, 2.507, 1.80518),  # 10
        (1922.312, d11, None),
        (60.074, 1.941, 1.834),
        (-138.475, 0.1, None),
        (21.836, 2.6, 1.7725),
        (164.256, 0.461, None),  # 15
        (-131.039, 1.1, 1.80518),
        (57.905, 5.5, None),
        (102.847, 1.2, 1.834),
        (13.921, 4.341, 1.48749),
        (-36.612, 0.166, None),  # 20
        (300.282, 2.1, 1.54072),
        (-39.912, d22, None),
        (-159.701, 1.3, 1.8061),
        (28.889, 0.611, None),
        (28.104, 3.664, 1.58144),  # 25
        (-321.541, d26, None),  # 26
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
