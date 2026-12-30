"""Zoom lens, 16 elements, 28.8 to 97 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d19, d24, d27
    1: (38.244, 3.483, 13.686, 0.769, 41.9235),
    2: (13.878, 13.045, 8.905, 5.551, 41.93192),
    3: (1.032, 27.185, 1.835, 12.62, 41.93401),
}


def rows(d7, d14, d19, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (134.892, 4.4, 1.5168),  # 1
        (-452.755, 0.1, None),
        (131.827, 2.0, 1.713),
        (38.599, 7.24, None),
        (-148.116, 3.47, 1.84666),  # 5
        (-56.656, 1.5, 1.755),
        (78.269, d7, None),
        (86.994, 4.43, 1.6968),
        (-41.1, 1.1, 1.84666),
        (-136.98, 0.1, None),  # 10
        (138.499, 3.22, 1.5168),
        (-68.497, 0.1, None),
        (27.471, 3.8, 1.5168),
        (74.306, d14, None),
        (94.094, 1.0, 1.5168),  # 15
        (42.714, 1.9, None),
        (-32.495, 1.0, 1.6968),
        (19.594, 2.06, 1.80518),
        (48.43, d19, None),
        (0.0, 3.92, 1.744),  # 20
        (-29.14, 0.1, None),
        (70.894, 7.5, 1.58913),
        (-21.126, 1.1, 1.80518),
        (0.0, d24, None),
        (265.754, 1.2, 1.713),  # 25
        (54.449, 3.4, 1.68893),
        (-302.512, d27, None),  # 27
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
