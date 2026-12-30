"""Zoom lens, 11 elements, 9.346 to 26.159 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d8, d10, d28
    1: (0.6, 0.5, 17.925, 0.2275509),
    2: (9.786, 1.149, 8.09, 0.2274055),
    3: (17.693, 0.5, 0.832, 0.2275535),
}


def rows(d4, d8, d10, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (26.8695, 1.7, 1.84666),  # 1
        (20.5387, 0.7, None),
        (22.6921, 6.3, 1.6968),
        (945.2768, d4, None),
        (76.0628, 0.9, 1.6968),  # 5
        (9.6436, 4.3, None),
        (-22.5195, 1.0, 1.6968),
        (39.8671, d8, None),
        (23.2241, 2.8, 1.84666),
        (-109.9618, d10, None),  # 10
        (0.0, 2.0, None),
        (-49.9601, 2.7, 1.834),
        (-30.5607, 0.15, None),
        (26.3497, 3.0, 1.6968),
        (-55.5503, 1.0, None),  # 15
        (-20.068, 1.2, 1.84666),
        (-99.7302, 4.3077, None),
        (420.838, 1.2, 1.84666),
        (27.6042, 1.2, None),
        (2221.2367, 4.0, 1.6968),  # 20
        (-19.5206, 0.15, None),
        (22.5048, 4.2, 1.6968),
        (-52.3526, 5.0, None),
        (0.0, 8.9, 1.51633),
        (0.0, 5.1, 1.54771),  # 25
        (0.0, 1.5, None),
        (0.0, 1.3, 1.51633),
        (0.0, d28, None),  # 28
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
