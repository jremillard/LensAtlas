"""Telephoto lens with liquid elements, 693 mm F/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16, d21
    1: (7.319, 3.606, 70.712),
    2: (8.168, 35.321, 38.148),
    3: (4.884, 73.727, 3.026),
}


def rows(d10, d16, d21):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (295.058, 29.35, 1.72342),  # 1
        (2147.773, 194.046, None),
        (-336.508, 6.65, 1.6668),
        (142.976, 1.939, 1.64269),
        (154.354, 10.66, 1.51633),  # 5
        (187.12, 0.3, 1.297816),
        (158.264, 36.11, 1.43875),
        (-217.194, 1.0, None),
        (197.008, 7.1, 1.7725),
        (120.25, d10, None),  # 10
        (131.697, 26.65, 1.57099),
        (-997.41, 8.342, None),
        (-253.396, 6.7, 1.6668),
        (-7530.388, 1.0, None),
        (153.695, 21.99, 1.58313),  # 15
        (-1143.0, d16, None),
        (-1774.18, 12.77, 1.762),
        (-114.09, 5.1, 1.80518),
        (217.156, 1.0, None),
        (180.721, 4.9, 1.56883),  # 20
        (120.764, d21, None),
        (116.519, 10.04, 1.72),
        (-194.521, 0.8, None),
        (0.0, 1.328, None),
        (153.44, 10.96, 1.62588),  # 25
        (-73.718, 4.48, 1.7725),
        (38.575, 67.521, None),
        (0.0, 8.644, None),
        (407.198, 10.31, 1.72047),
        (-30.434, 2.6, 1.78472),  # 30
        (-55.689, 10.6, None),
        (-67.564, 2.8, 1.804),
        (57.597, 5.732, None),
        (67.91, 6.94, 1.71736),
        (-114.579, 68.0, None),  # 35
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
print(json.dumps(out))
