"""Zoom lens, 13 elements, 29 to 82.1 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d25
    1: (41.51, 1.187, 36.61539),
    2: (11.229, 7.647, 49.15798),
    3: (0.784, 13.631, 60.7763),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (131.024, 4.45, 1.60311),  # 1
        (642381.687, 0.12, None),
        (74.19, 1.92, 1.804),
        (21.614, 8.98, None),
        (350.693, 4.54, 1.63636),  # 5
        (-61.719, 0.78, None),
        (-55.671, 1.4, 1.804),
        (89.969, 1.12, None),
        (34.879, 3.01, 1.80518),
        (62.555, d10, None),  # 10
        (44.496, 2.96, 1.713),
        (-1047.465, 0.13, None),
        (25.777, 2.98, 1.7725),
        (50.599, 3.15, None),
        (25.778, 2.67, 1.6968),  # 15
        (54.439, 0.99, None),
        (410.781, 2.25, 1.84666),
        (17.137, 2.18, None),
        (65.163, 5.72, 1.7495),
        (-49.823, d20, None),  # 20
        (-258.095, 1.75, 1.56732),
        (-76.57, 1.07, 1.79952),
        (57.414, 2.7, None),
        (75.198, 2.29, 1.64769),
        (-155.372, d25, None),  # 25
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
