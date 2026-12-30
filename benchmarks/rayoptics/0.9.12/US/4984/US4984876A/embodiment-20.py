"""Zoom lens, 8 elements, 20.3 to 9.2 mm, f/1.75 to 1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (11.334, 2.6, 1.5, 2.0, 1.863655),
    2: (5.601, 8.33, 1.415, 2.085, 1.864195),
    3: (1.0, 12.934, 1.866, 1.634, 1.863301),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.598, 1.2, 1.80518),  # 1
        (16.831, 1.1, None),
        (21.347, 4.2, 1.713),
        (-73.662, d4, None),
        (-60.811, 1.0, 1.713),  # 5
        (8.651, 1.9, None),
        (8.457, 2.2, 1.84666),
        (9.546, d8, None),
        (0.0, d9, None),
        (9.944, 3.9, 1.78831),  # 10
        (-23.192, 1.6, None),
        (-10.234, 4.0, 1.80518),
        (11.457, 0.9, None),
        (70.576, 2.7, 1.7725),
        (-13.77, 0.1, None),  # 15
        (12.779, 3.3, 1.7725),
        (231.473, d17, None),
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
