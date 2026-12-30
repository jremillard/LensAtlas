"""Zoom lens, 9 elements, 6.27 to 11.95 mm, f/3.91 to 3.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16, d18
    1: (0.67, 7.62, 3.08, 3.18, 0.708456),
    2: (3.91, 4.37, 2.6, 3.67, 0.701967),
    3: (7.16, 1.13, 2.21, 4.05, 0.708271),
}


def rows(d3, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (16.387, 0.7, 1.84666),  # 1
        (11.546, 2.84, 1.804),
        (56.143, d3, None),
        (36.35, 0.5, 1.84666),
        (4.652, 2.24, None),  # 5
        (-10.299, 0.5, 1.51633),
        (6.292, 2.37, 1.84666),
        (-37.952, d8, None),
        (0.0, 0.7, None),
        (6.183, 1.5, 1.883),  # 10
        (-38.045, 0.31, None),
        (7.826, 1.49, 1.60562),
        (-4.029, 1.27, 1.84666),
        (4.0, d14, None),
        (24.927, 1.66, 1.883),  # 15
        (-10.044, d16, None),
        (0.0, 2.21, 1.5168),
        (0.0, d18, None),  # 18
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
