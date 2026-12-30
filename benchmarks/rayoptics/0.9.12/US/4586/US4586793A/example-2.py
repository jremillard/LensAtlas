"""Zoom lens, 11 elements, 100 to 192.17 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d22
    1: (76.41, 113.75),
    2: (27.96, 150.0),
    3: (2.75, 186.25),
}


def rows(d6, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (161.365, 7.77, 1.65844),  # 1
        (56.458, 21.2, None),
        (-257.404, 6.1, 1.6968),
        (125.942, 6.02, None),
        (101.936, 14.35, 1.68893),  # 5
        (-806.464, d6, None),
        (137.406, 9.21, 1.61765),
        (1285.594, 0.28, None),
        (102.581, 11.28, 1.62299),
        (429.493, 7.44, None),  # 10
        (0.0, 0.0, None),
        (60.525, 12.75, 1.60738),
        (-6238.789, 1.52, None),
        (-367.209, 6.66, 1.84666),
        (51.006, 9.99, None),  # 15
        (162.919, 9.33, 1.62004),
        (-104.526, 0.74, None),
        (1325.943, 5.51, 1.56384),
        (88.568, 8.33, None),
        (151.114, 6.39, 1.62374),  # 20
        (56.652, 10.7, 1.62004),
        (705.265, d22, None),  # 22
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
