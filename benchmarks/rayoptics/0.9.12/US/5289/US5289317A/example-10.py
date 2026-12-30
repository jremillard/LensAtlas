"""Zoom lens, 10 elements, 36.22 to 101.94 mm, f/2.9 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (19.2, 8.2, 11.40607),
    2: (9.11, 2.66, 33.26047),
    3: (0.74, 0.69, 59.67562),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-80.18, 1.7, 1.6968),  # 1
        (24.36, 2.88, None),
        (29.0, 3.76, 1.68893),
        (127.96, d4, None),
        (48.25, 2.98, 1.51633),  # 5
        (-60.51, 0.2, None),
        (22.94, 6.8, 1.58267),
        (-23.54, 2.09, 1.84666),
        (117.47, 1.57, None),
        (0.0, 2.63, None),  # 10
        (44.19, 1.2, 1.834),
        (20.7, 1.42, None),
        (50.37, 3.79, 1.64769),
        (-31.99, d14, None),
        (246.66, 3.72, 1.62004),  # 15
        (-24.28, 2.08, None),
        (-22.3, 1.2, 1.744),
        (69.07, 4.94, None),
        (-16.6, 1.5, 1.62299),
        (-28.5, d20, None),  # 20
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
