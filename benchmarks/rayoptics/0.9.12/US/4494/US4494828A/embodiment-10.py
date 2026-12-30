"""Zoom lens, 15 elements, 35.9 to 102.7 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d27
    1: (1.0, 14.717, 8.181, 54.33704),
    2: (11.375, 7.985, 4.181, 65.06721),
    3: (20.716, 1.5, 1.681, 74.0489),
}


def rows(d5, d14, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (166.667, 2.0, 1.80518),  # 1
        (53.476, 6.2, 1.691),
        (-876.846, 0.186, None),
        (44.857, 4.8, 1.691),
        (192.5, d5, None),  # 5
        (94.404, 1.5, 1.7545),
        (15.312, 3.6, None),
        (-403.302, 1.5, 1.6968),
        (37.341, 0.5, None),
        (22.52, 3.5, 1.80518),  # 10
        (245.926, 1.6, None),
        (-33.498, 1.0, 1.72),
        (20.0, 3.0, 1.807),
        (74.385, d14, None),
        (92.618, 3.5, 1.58913),  # 15
        (-69.103, 0.15, None),
        (33.553, 3.0, 1.53241),
        (-100.0, 1.5, 1.80518),
        (148.223, d19, None),
        (25.877, 3.556, 1.60565),  # 20
        (122.95, 4.344, None),
        (-54.33, 4.646, 1.80518),
        (30.242, 2.398, None),
        (-217.424, 3.431, 1.56994),
        (-29.136, 0.2, None),  # 25
        (42.629, 4.67, 1.57616),
        (-115.579, d27, None),  # 27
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
