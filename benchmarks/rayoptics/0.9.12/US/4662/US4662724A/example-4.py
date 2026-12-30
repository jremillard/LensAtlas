"""Zoom lens, 15 elements, 70 to 243 mm, f/3.6 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d26
    1: (1.4, 28.34, 13.95, 39.306143),
    2: (25.16, 15.4, 7.88, 58.322672),
    3: (45.22, 1.16, 6.07, 74.360793),
}


def rows(d5, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (183.309, 1.7, 1.7495),  # 1
        (69.405, 8.5, 1.48749),
        (-615.405, 0.2, None),
        (85.493, 8.0, 1.48749),
        (-343.267, d5, None),  # 5
        (-226.836, 2.33, 1.68893),
        (-94.901, 0.91, 1.80218),
        (46.719, 5.77, None),
        (-36.26, 0.91, 1.58913),
        (69.934, 4.05, 1.90837),  # 10
        (-269.87, d11, None),
        (154.897, 3.8, 1.53172),
        (-89.928, 0.2, None),
        (119.596, 6.8, 1.4645),
        (-45.776, 1.5, 1.79504),  # 15
        (-144.281, d16, None),
        (54.151, 5.0, 1.6172),
        (-234.657, 3.9, None),
        (-374.065, 3.2, 1.4645),
        (-71.582, 1.4, None),  # 20
        (-70.524, 1.6, 1.80518),
        (-251.71, 46.2, None),
        (-23.53, 2.3, 1.713),
        (-41.275, 0.1, None),
        (824.875, 2.8, 1.68893),  # 25
        (-134.245, d26, None),  # 26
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
