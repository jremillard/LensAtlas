"""Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (8.42, 2.5, 1.6, 2.0, 0.132923),
    2: (4.386, 6.534, 1.417, 2.183, 0.132526),
    3: (1.0, 9.919, 1.602, 1.998, 0.132209),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (21.053, 1.2, 1.84666),  # 1
        (14.706, 1.2, None),
        (17.065, 4.4, 1.713),
        (-102.184, d4, None),
        (-111.124, 0.9, 1.713),  # 5
        (6.982, 1.5, None),
        (6.976, 2.0, 1.846),
        (7.805, d8, None),
        (0.0, d9, None),
        (8.831, 3.0, 1.78831),  # 10
        (-27.694, 1.9, None),
        (-8.498, 2.7, 1.84666),
        (12.29, 0.7, None),
        (-1269.454, 3.0, 1.78831),
        (-9.12, 0.1, None),  # 15
        (10.662, 3.1, 1.78831),
        (86.436, d17, None),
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
