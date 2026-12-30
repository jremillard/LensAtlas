"""Zoom lens, 13 elements, 100 to 288.3 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d26
    1: (161.05, 3.47, 132.8744),
    2: (44.81, 25.91, 174.5732),
    3: (1.88, 48.84, 217.1664),
}


def rows(d10, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (598.17, 16.52, 1.60311),  # 1
        (-2590.27, 0.52, None),
        (348.33, 5.23, 1.7725),
        (75.24, 28.92, None),
        (929.78, 5.23, 1.7725),  # 5
        (341.16, 5.04, None),
        (1107.87, 6.97, 1.6968),
        (353.53, 0.57, None),
        (115.71, 11.65, 1.80518),
        (219.07, d10, None),  # 10
        (124.97, 10.29, 1.7725),
        (22136.43, 6.5, None),
        (102.09, 11.31, 1.72),
        (188.68, 0.49, None),
        (89.48, 9.23, 1.72),  # 15
        (175.47, 4.97, None),
        (-873.45, 6.51, 1.84666),
        (66.25, 11.5, None),
        (439.7, 9.95, 1.63636),
        (-115.73, d20, None),  # 20
        (957.54, 6.97, 1.59551),
        (-3800.13, 3.48, None),
        (-360.19, 6.97, 1.83481),
        (144.43, 5.23, None),
        (210.86, 10.45, 1.66755),  # 25
        (-265.55, d26, None),  # 26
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
