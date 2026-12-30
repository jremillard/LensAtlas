"""Zoom lens, 11 elements, 29 to 67.8 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19, d20, d23
    1: (30.479, 0.167, 2.15, 36.194627),
    2: (9.641, 6.117, 11.075, 36.181813),
    3: (0.728, 12.068, 20.0, 36.168643),
}


def rows(d8, d19, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (101.01, 3.8, 1.60311),  # 1
        (-330.75, 0.12, None),
        (454.54, 1.85, 1.834),
        (20.54, 6.45, None),
        (-176.85, 1.5, 1.7725),  # 5
        (63.28, 2.22, None),
        (37.82, 3.5, 1.84666),
        (364.99, d8, None),
        (38.75, 3.0, 1.6516),
        (-1402.87, 1.7, None),  # 10
        (0.0, 0.7, None),
        (26.09, 3.6, 1.60311),
        (68.02, 0.12, None),
        (20.0, 4.3, 1.51633),
        (36.83, 1.43, None),  # 15
        (725.62, 2.94, 1.84666),
        (16.34, 2.0, None),
        (68.26, 2.8, 1.7495),
        (-43.49, d19, None),
        (0.0, d20, None),  # 20
        (-72.22, 1.3, 1.72),
        (90.17, 4.1, 1.54072),
        (-47.58, d23, None),  # 23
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
