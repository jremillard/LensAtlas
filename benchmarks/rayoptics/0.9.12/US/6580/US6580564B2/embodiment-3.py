"""Wide-angle zoom projection lens, 1.1 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d15, d18, d21
    1: (1e10, 0.754, 0.452, 0.78, 0.562, 0.46),
    2: (1e10, 0.754, 0.375, 0.695, 0.666, 0.518),
    3: (1e10, 0.754, 0.329, 0.639, 0.708, 0.577),
    4: (30.65, 0.634, 0.585, 0.78, 0.562, 0.46),
    5: (30.65, 0.634, 0.507, 0.695, 0.666, 0.518),
    6: (30.65, 0.634, 0.462, 0.639, 0.708, 0.577),
}


def rows(d6, d9, d15, d18, d21):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (3.199, 0.609, 1.51633),  # 1
        (14.859, 0.022, None),
        (1.72, 0.125, 1.713),
        (1.107, 0.627, None),
        (12.109, 0.111, 1.834),  # 5
        (1.276, d6, None),
        (-1.968, 0.084, 1.62041),
        (4.238, 0.303, 1.51742),
        (-2.621, d9, None),
        (-24.18, 0.218, 1.804),  # 10
        (-2.481, 0.008, None),
        (5.746, 0.159, 1.84666),
        (-16.551, 0.094, None),
        (-3.137, 0.084, 1.56883),
        (-9.864, d15, None),  # 15
        (26.646, 0.238, 1.497),
        (-1.264, 0.096, 1.834),
        (-1.722, d18, None),
        (1.168, 0.223, 1.804),
        (-6.751, 0.047, 1.71736),  # 20
        (0.908, d21, None),
        (-1.129, 0.058, 1.84666),
        (2.87, 0.306, 1.51633),
        (-1.788, 0.008, None),
        (10.239, 0.286, 1.7725),  # 25
        (-2.023, 0.008, None),
        (2.467, 0.239, 1.84666),
        (-36.618, 0.195, None),
        (0.0, 1.192, 1.51633),
        (0.0, 0.258228, None),  # 30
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
