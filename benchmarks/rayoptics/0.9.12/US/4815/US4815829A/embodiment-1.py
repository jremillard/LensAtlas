"""Zoom lens, 12 elements, 72.36 to 192.74 mm, f/3.63 to 4.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d21
    1: (1.66, 24.91, 44.466107),
    2: (29.11, 14.47, 48.753551),
    3: (41.74, 1.5, 62.501053),
}


def rows(d3, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (83.878, 2.75, 1.7618),  # 1
        (44.922, 11.21, 1.61484),
        (-323.79, d3, None),
        (-221.601, 1.95, 1.79952),
        (103.684, 3.44, None),  # 5
        (-64.073, 1.72, 1.713),
        (53.652, 1.45, None),
        (51.509, 4.88, 1.80518),
        (-114.788, 1.88, 1.7725),
        (110.017, d10, None),  # 10
        (184.354, 4.0, 1.713),
        (-94.813, 0.1, None),
        (50.139, 7.5, 1.51633),
        (-63.637, 1.89, 1.7847),
        (144.542, 0.3, None),  # 15
        (37.545, 5.2, 1.51633),
        (145.782, 29.41, None),
        (70.856, 7.01, 1.60717),
        (-86.213, 5.09, None),
        (-26.892, 1.7, 1.7725),  # 20
        (-153.366, d21, None),  # 21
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
