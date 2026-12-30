"""Zoom lens, 11 elements, 39.2 to 111.7 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d15, d21
    1: (2.0053, 3.8056, 4.2014, 15.1344, 10.128168),
    2: (11.543, 5.0756, 2.9314, 4.8474, 37.209634),
    3: (15.3403, 6.3456, 1.6614, 1.7994, 52.445856),
}


def rows(d4, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (39.1761, 1.651, 1.80518),  # 1
        (21.5442, 0.635, None),
        (21.2695, 3.937, 1.6228),
        (-344.9316, d4, None),
        (-52.531, 1.27, 1.77279),  # 5
        (17.2373, 2.921, 1.7552),
        (-135.3903, d7, None),
        (-20.1769, 1.27, 1.77279),
        (-152.8922, d9, None),
        (0.0, 1.905, None),  # 10
        (90.5093, 2.032, 1.62041),
        (-29.2096, 0.127, None),
        (45.0709, 3.429, 1.5186),
        (-11.643, 1.524, 1.80518),
        (-20.5732, d15, None),  # 15
        (-54.9808, 3.175, 1.80518),
        (-21.9497, 0.635, None),
        (-49.2045, 1.524, 1.84042),
        (-143.2813, 4.191, None),
        (-14.9454, 1.524, 1.77279),  # 20
        (-283.9813, d21, None),  # 21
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
print(json.dumps(out))
