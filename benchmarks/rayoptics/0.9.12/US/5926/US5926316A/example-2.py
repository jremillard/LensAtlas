"""Zoom projection lens for liquid crystal panels, f = 104.1 to 166.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17
    1: (50.47, 0.0, 198.0),
    2: (4.61, 78.35, 198.0),
}


def rows(d6, d16, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (107.552, 3.8, 1.60311),  # 1
        (51.599, 9.47, None),
        (546.693, 3.0, 1.60311),
        (67.168, 18.34, None),
        (69.754, 7.3, 1.80518),  # 5
        (103.771, d6, None),
        (132.689, 7.3, 1.58144),
        (-119.046, 26.1, None),
        (-52.52, 2.5, 1.80518),
        (-190.633, 16.44, None),  # 10
        (-247.16, 3.0, 1.76182),
        (1274.621, 4.04, None),
        (-138.731, 7.5, 1.60311),
        (-55.617, 0.2, None),
        (353.457, 7.25, 1.60311),  # 15
        (-134.818, d16, None),
        (0.0, d17, None),
        (175.601, 12.0, 1.51633),
        (0.0, 16.15106, None),  # 19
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
