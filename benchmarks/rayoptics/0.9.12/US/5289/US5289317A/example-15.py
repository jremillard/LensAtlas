"""Zoom lens, 10 elements, 36.19 to 130.51 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (24.22, 12.19, 11.04051),
    2: (9.65, 3.24, 42.87406),
    3: (0.98, 0.48, 79.97633),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-87.6, 1.75, 1.7725),  # 1
        (26.42, 2.35, None),
        (28.26, 5.33, 1.58347),
        (-2878.99, d4, None),
        (40.19, 2.73, 1.51633),  # 5
        (-160.34, 0.2, None),
        (29.79, 4.68, 1.57135),
        (-27.74, 1.19, 1.84666),
        (-737.02, 7.54, None),
        (0.0, 1.15, None),  # 10
        (77.19, 1.33, 1.834),
        (24.48, 0.67, None),
        (41.72, 2.55, 1.68893),
        (-49.37, d14, None),
        (38.93, 3.5, 1.59551),  # 15
        (-42.87, 0.19, None),
        (185.98, 1.3, 1.834),
        (27.46, 5.62, None),
        (-14.34, 1.5, 1.62299),
        (-61.83, d20, None),  # 20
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
