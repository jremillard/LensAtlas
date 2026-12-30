"""Zoom lens, 15 elements, 29 to 101.53 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d28
    1: (1.91, 15.46, 2.2, 6.97, 38.029648),
    2: (14.12, 8.85, 5.15, 4.02, 43.947648),
    3: (29.26, 2.13, 7.88, 1.29, 50.809413),
}


def rows(d5, d13, d19, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (100.573, 2.0, 1.84666),  # 1
        (50.509, 5.7, 1.6968),
        (233.318, 0.12, None),
        (45.952, 4.8, 1.713),
        (130.547, d5, None),  # 5
        (58.722, 1.2, 1.834),
        (13.172, 5.73, None),
        (-70.164, 1.1, 1.804),
        (33.861, 0.1, None),
        (22.714, 4.35, 1.84666),  # 10
        (-52.072, 0.6, None),
        (-30.56, 1.1, 1.83481),
        (345.585, d13, None),
        (0.0, 0.0, None),
        (24.449, 1.2, 1.84666),  # 15
        (13.714, 5.85, 1.60311),
        (-42.361, 0.12, None),
        (29.244, 2.05, 1.7725),
        (72.044, d19, None),
        (-51.388, 3.35, 1.7552),  # 20
        (-12.692, 1.1, 1.804),
        (87.855, d22, None),
        (214.12, 5.45, 1.48749),
        (-17.471, 0.12, None),
        (70.487, 2.6, 1.6968),  # 25
        (-89.327, 3.04, None),
        (-18.092, 1.4, 1.84666),
        (-58.272, d28, None),  # 28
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
