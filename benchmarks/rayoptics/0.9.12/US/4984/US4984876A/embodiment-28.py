"""Zoom lens, 9 elements, 22.2 to 9.2 mm, f/1.9 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d20
    1: (12.094, 1.5, 1.5, 2.0, 0.663568),
    2: (6.179, 7.415, 1.603, 1.897, 0.6637264),
    3: (0.8, 12.794, 2.288, 1.212, 0.6638717),
}


def rows(d4, d9, d10, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (27.821, 1.3, 1.84666),  # 1
        (17.042, 1.2, None),
        (19.503, 4.8, 1.713),
        (-90.072, d4, None),
        (41.743, 0.9, 1.78831),  # 5
        (12.21, 2.1, None),
        (-12.39, 0.9, 1.717),
        (15.049, 2.3, 1.80518),
        (-43.586, d9, None),
        (0.0, d10, None),  # 10
        (161.125, 2.1, 1.7725),
        (-19.907, 0.1, None),
        (8.02, 2.9, 1.7725),
        (-6231.694, 0.5, None),
        (-42.416, 3.5, 1.80518),  # 15
        (5.752, 1.2, None),
        (16.835, 2.7, 1.78831),
        (-25.029, d18, None),
        (0.0, 8.5, 1.5168),
        (0.0, d20, None),  # 20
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
