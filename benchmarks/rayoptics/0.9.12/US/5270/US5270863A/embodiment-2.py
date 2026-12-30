"""Zoom lens, 6 elements, 10 to 20 mm, f/5 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (9.43, 5.328, 5.478, 1.160832),
    2: (5.226, 7.362, 7.648, 1.161249),
    3: (1.0, 5.281, 13.985, 1.16158),
}


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (154.4524, 1.0, 1.7725),  # 1
        (6.9847, 3.1376, None),
        (9.6056, 1.9, 1.80518),
        (13.8184, d4, None),
        (0.0, 0.2, None),  # 5
        (16.2959, 1.6, 1.79952),
        (-16.3073, 0.2, None),
        (7.1803, 2.0082, 1.57309),
        (-10.5937, 3.1891, 1.80518),
        (5.2586, d10, None),  # 10
        (28.3967, 1.9, 1.56732),
        (-24.1392, d12, None),
        (0.0, 0.6, 1.51633),
        (0.0, d14, None),  # 14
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
