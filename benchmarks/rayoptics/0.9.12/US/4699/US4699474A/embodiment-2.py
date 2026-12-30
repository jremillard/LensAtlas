"""Zoom lens, 15 elements, 12 to 72 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.6  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.158, 24.27, 7.086, 18.19328),
    2: (16.349, 7.396, 8.768, 18.19306),
    3: (25.709, 5.442, 1.363, 18.19331),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (89.746, 2.0, 1.80518),  # 1
        (41.295, 9.8, 1.62041),
        (-336.045, 0.2, None),
        (37.306, 7.3, 1.62041),
        (156.965, d5, None),  # 5
        (153.438, 0.9, 1.755),
        (15.429, 4.43, None),
        (-27.502, 0.75, 1.713),
        (20.91, 3.2, 1.84666),
        (1064.952, d10, None),  # 10
        (-20.479, 0.9, 1.58913),
        (-110.815, d12, None),
        (-65.467, 2.7, 1.58913),
        (-26.181, 0.1, None),
        (115.874, 2.6, 1.58913),  # 15
        (-55.621, 4.24, None),
        (20.258, 4.65, 1.5168),
        (-1102.88, 0.3, None),
        (50.005, 2.2, 1.5168),
        (114.826, 1.43, None),  # 20
        (-53.43, 1.05, 1.80518),
        (525.952, 10.5, None),
        (730.603, 1.1, 1.80518),
        (19.662, 3.9, None),
        (60.358, 3.0, 1.713),  # 25
        (-29.22, 0.12, None),
        (17.401, 2.5, 1.713),
        (35.957, d28, None),  # 28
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
