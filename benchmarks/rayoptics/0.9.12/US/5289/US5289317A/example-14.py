"""Zoom lens, 10 elements, 36.21 to 130.51 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (25.18, 8.83, 10.208855),
    2: (11.46, 1.88, 38.724918),
    3: (0.85, 0.47, 72.571026),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-92.65, 1.75, 1.7725),  # 1
        (28.49, 2.1, None),
        (30.18, 4.41, 1.58347),
        (1023.82, d4, None),
        (49.55, 2.37, 1.51633),  # 5
        (-193.6, 0.19, None),
        (28.86, 5.57, 1.57135),
        (-26.28, 1.37, 1.84666),
        (-333.68, 4.34, None),
        (0.0, 6.32, None),  # 10
        (71.21, 1.33, 1.834),
        (22.22, 0.37, None),
        (29.49, 2.78, 1.68893),
        (-47.57, d14, None),
        (88.47, 3.03, 1.59551),  # 15
        (-36.86, 3.29, None),
        (-37.03, 1.3, 1.834),
        (57.48, 4.8, None),
        (-16.51, 1.5, 1.62299),
        (-36.22, d20, None),  # 20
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
