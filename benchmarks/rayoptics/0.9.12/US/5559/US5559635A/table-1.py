"""Zoom lens, 9 elements, 36 to 68 mm, f/3.32 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d21
    1: (23.261, 43.69),
    2: (8.565, 54.61),
    3: (0.386, 66.09),
}


def rows(d8, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.52216),  # 1
        (0.0, 1.2, None),
        (33.177, 1.7, 1.72),
        (16.693, 7.4, None),
        (-113.68, 1.2, 1.72),  # 5
        (49.947, 0.4, None),
        (28.363, 3.6, 1.75692),
        (130.696, d8, None),
        (37.413, 2.5, 1.62041),
        (-64.669, 0.1, None),  # 10
        (16.727, 4.1, 1.6516),
        (325.097, 1.1, 1.65128),
        (17.0, 2.5, None),
        (0.0, 1.5, None),
        (-23.459, 1.4, 1.72825),  # 15
        (-60.009, 0.1, None),
        (139.184, 1.4, 1.72825),
        (21.995, 1.283, None),
        (47.83, 2.6, 1.62004),
        (-23.035, 1.5, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
