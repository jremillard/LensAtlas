"""Zoom lens for document scanners, 8 elements, 33.373 to 52.505 mm, f/5.51 to 7.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (25.629, 8.546, 15.668),
    2: (2.039, 2.186, 45.591),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-1605.402, 2.5, 1.834),  # 1
        (32.149, 7.28, None),
        (33.069, 3.53, 1.84666),
        (62.382, d4, None),
        (30.379, 4.45, 1.6968),  # 5
        (-151.69, 0.2, None),
        (18.945, 4.13, 1.60311),
        (43.571, 0.64, None),
        (-107.861, 5.85, 1.7211),
        (16.102, 1.38, None),  # 10
        (0.0, 1.9, None),
        (23.48, 5.79, 1.48749),
        (-40.624, d13, None),
        (-42.72, 5.0, 1.76182),
        (-29.749, 6.0, None),  # 15
        (-14.663, 2.5, 1.65844),
        (-30.572, 0.0, None),
        (0.0, 0.7, 1.51633),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
