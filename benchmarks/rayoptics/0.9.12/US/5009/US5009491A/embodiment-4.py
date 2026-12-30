"""Zoom lens, 10 elements, 9.2 to 26.5 mm, f/1.63 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (37.053, 2.617, 0.8940019),
    2: (16.765, 9.115, 0.8942493),
    3: (2.8, 22.0, 0.8943831),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-125.846, 1.3, 1.6172),  # 1
        (13.652, 3.1, 1.80518),
        (21.561, d3, None),
        (5247.416, 1.0, 1.80518),
        (28.258, 3.1, 1.5168),  # 5
        (-28.191, 0.1, None),
        (21.573, 2.7, 1.58913),
        (-86.791, d8, None),
        (0.0, 1.4, None),
        (6.994, 2.3, 1.744),  # 10
        (10.892, 1.0, None),
        (55.132, 1.8, 1.7569),
        (5.94, 2.3, None),
        (-21.548, 1.5, 1.6935),
        (-14.136, 0.1, None),  # 15
        (15.18, 2.2, 1.6935),
        (-49.648, 2.0, None),
        (0.0, 8.5, 1.45851),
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
