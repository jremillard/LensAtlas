"""Zoom lens, 11 elements, 36.23 to 145.03 mm, f/3.6 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20, d22
    1: (24.48, 8.65, 0.7, 9.842683),
    2: (10.9, 1.76, 37.46, 7.719509),
    3: (1.75, 0.41, 80.05, 4.783174),
}


def rows(d4, d14, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-87.43, 1.75, 1.83481),  # 1
        (27.78, 2.71, None),
        (31.63, 4.44, 1.74077),
        (563.42, d4, None),
        (40.87, 3.56, 1.51633),  # 5
        (-70.62, 0.2, None),
        (28.08, 5.86, 1.58267),
        (-28.91, 1.63, 1.84666),
        (161.82, 5.48, None),
        (0.0, 2.61, None),  # 10
        (44.12, 1.33, 1.834),
        (22.6, 0.81, None),
        (44.1, 2.48, 1.68893),
        (-65.35, d14, None),
        (512.26, 2.28, 1.58144),  # 15
        (-35.38, 0.1, None),
        (53.4, 1.3, 1.834),
        (29.51, 5.56, None),
        (-14.7, 1.5, 1.60311),
        (-409.71, d20, None),  # 20
        (-499.37, 3.75, 1.60311),
        (-72.47, d22, None),  # 22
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
