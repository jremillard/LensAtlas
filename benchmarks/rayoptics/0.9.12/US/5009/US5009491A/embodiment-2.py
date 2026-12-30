"""Zoom lens, 10 elements, 11.2 to 32.3 mm, f/1.62 to 2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.56  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (30.459, 1.0, 2.480702),
    2: (18.713, 6.931, 2.480755),
    3: (2.8, 30.105, 2.480618),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-72.337, 1.3, 1.691),  # 1
        (15.385, 2.7, 1.80518),
        (32.644, d3, None),
        (-234.791, 2.5, 1.691),
        (-26.387, 0.1, None),  # 5
        (20.859, 4.1, 1.691),
        (-32.359, 1.2, 1.80518),
        (46.371, d8, None),
        (0.0, 1.3, None),
        (8.315, 2.5, 1.805),  # 10
        (14.197, 0.8, None),
        (2907.23, 2.1, 1.7545),
        (7.559, 2.1, None),
        (-25.475, 1.8, 1.6935),
        (-12.031, 0.1, None),  # 15
        (21.195, 2.0, 1.6935),
        (-86.5, 2.0, None),
        (0.0, 8.0, 1.45851),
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
