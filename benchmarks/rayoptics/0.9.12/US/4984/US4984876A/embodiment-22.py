"""Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.75 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (11.089, 2.9, 1.6, 2.0, 0.367336),
    2: (5.237, 8.751, 1.516, 2.084, 0.3671581),
    3: (1.0, 12.989, 1.807, 1.793, 0.3676763),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (26.786, 1.3, 1.84666),  # 1
        (17.279, 1.2, None),
        (20.612, 3.9, 1.713),
        (-108.133, d4, None),
        (-49.914, 1.0, 1.713),  # 5
        (9.569, 1.7, None),
        (9.914, 2.3, 1.84666),
        (12.779, d8, None),
        (0.0, d9, None),
        (-62.323, 1.9, 1.7725),  # 10
        (-15.759, 0.1, None),
        (8.558, 2.7, 1.7725),
        (-242.796, 0.6, None),
        (-31.879, 4.0, 1.80518),
        (6.669, 1.2, None),  # 15
        (16.482, 2.894, 1.78831),
        (-21.289, d17, None),
        (0.0, 8.6, 1.5168),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
