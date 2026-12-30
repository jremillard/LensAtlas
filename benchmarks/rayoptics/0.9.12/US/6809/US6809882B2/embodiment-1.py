"""Zoom lens, 10 elements, 2.29 to 4.58 mm, f/1.46 to 1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

POSITIONS = {  # d8, d9, d19, d21
    1: (10.53, 4.27, 3.44, 0.00261281),
    2: (4.43, 2.89, 4.83, -0.007431968),
    3: (2.07, 1.5, 6.21, -0.005343904),
}


def rows(d8, d9, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (20.99, 1.19, 1.7725),  # 1
        (6.34, 1.56, None),
        (9.78, 1.07, 1.7725),
        (6.3, 2.41, None),
        (-24.2, 0.94, 1.71299),  # 5
        (9.23, 0.49, None),
        (9.5, 2.17, 1.84665),
        (123.23, d8, None),
        (0.0, d9, None),
        (11.2, 1.84, 1.80609),  # 10
        (-47.35, 0.16, None),
        (8.2, 1.81, 1.62041),
        (171.9, 0.38, None),
        (-14.16, 1.6, 1.84665),
        (7.26, 0.39, None),  # 15
        (21.36, 1.78, 1.62041),
        (-10.03, 0.17, None),
        (15.61, 1.72, 1.69679),
        (-20.03, d19, None),
        (0.0, 3.32, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
