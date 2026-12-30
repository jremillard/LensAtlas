"""Zoom lens for document scanners, 8 elements, 36.529 to 52.057 mm, f/5.03 to 6.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (19.898, 11.968, 16.454),
    2: (2.279, 7.66, 38.377),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-1605.856, 2.5, 1.834),  # 1
        (32.222, 6.53, None),
        (32.095, 3.21, 1.84666),
        (59.983, d4, None),
        (35.463, 3.16, 1.6968),  # 5
        (-122.786, 0.2, None),
        (19.47, 3.58, 1.60311),
        (47.777, 1.0, None),
        (-92.035, 6.47, 1.69895),
        (17.159, 1.54, None),  # 10
        (0.0, 2.37, None),
        (23.6, 6.41, 1.48749),
        (-36.917, d13, None),
        (-109.559, 3.55, 1.69895),
        (-56.19, 3.45, None),  # 15
        (-14.456, 4.04, 1.51633),
        (-38.523, 0.0, None),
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
