"""Zoom lens, 13 elements, 9.25 to 52.5 mm, f/1.65 to 2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (1.0, 19.367, 5.633, 10.156652),
    2: (12.85, 6.602, 6.548, 10.156965),
    3: (19.9, 4.6, 1.5, 10.156777),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (111.11111, 1.3, 1.80518),  # 1
        (34.53352, 4.8, 1.5168),
        (-62.0217, 0.1, None),
        (25.72312, 3.0, 1.713),
        (76.70563, d5, None),  # 5
        (68.66689, 0.9, 1.7725),
        (12.37432, 2.8, None),
        (-14.86682, 0.8, 1.713),
        (13.78948, 2.8, 1.80518),
        (-80.30449, d10, None),  # 10
        (-26.20006, 0.9, 1.805),
        (641.10514, d12, None),
        (50.44187, 4.0, 1.7725),
        (-26.74399, 0.2, None),
        (0.0, 5.0, 1.5168),  # 15
        (0.0, 1.5, None),
        (0.0, 2.0, None),
        (24.83499, 3.8, 1.713),
        (-139.88225, 2.1, None),
        (-16.38216, 0.8, 1.80741),  # 20
        (-244.38585, 8.09, None),
        (66.99445, 4.0, 1.6935),
        (-23.22788, 0.48, None),
        (37.33765, 0.8, 1.80518),
        (12.00056, 3.14, None),  # 25
        (16.69376, 3.8, 1.72),
        (-69.45368, 5.14, None),
        (0.0, 5.5, 1.5168),
        (0.0, d29, None),  # 29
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
