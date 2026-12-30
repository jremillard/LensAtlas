"""Zoom lens, 10 elements, 51.5 to 97.5 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d19
    1: (3.5, 9.5, 12.25, 35.983192),
    2: (13.333, 5.6, 8.671, 43.461041),
    3: (25.852, 2.5, 1.5, 53.732879),
}


def rows(d4, d10, d16, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (37.368, 1.2, 1.84666),  # 1
        (27.753, 1.0, None),
        (27.88, 4.3, 1.618),
        (976.581, d4, None),
        (-26.558, 1.0, 1.744),  # 5
        (40.048, 1.3, None),
        (-41.753, 1.118, 1.66892),
        (55.677, 0.2, None),
        (43.599, 2.0, 1.80518),
        (-49.149, d10, None),  # 10
        (-4144.386, 2.2, 1.618),
        (-31.332, 0.1, None),
        (45.732, 4.5, 1.618),
        (-20.823, 0.5, None),
        (-19.513, 1.2, 1.84666),  # 15
        (-38.552, d16, None),
        (187.848, 2.2, 1.61293),
        (-111.081, 1.2, 1.62041),
        (29.773, d19, None),  # 19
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
