"""Zoom lens, 11 elements, 100 to 195 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d22
    1: (64.94, 84.427644),
    2: (20.73, 113.581866),
    3: (0.33, 139.812474),
}


def rows(d6, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (241.483, 3.61, 1.834),  # 1
        (56.89, 10.71, None),
        (-3723.676, 2.93, 1.804),
        (227.643, 4.53, None),
        (84.819, 6.44, 1.80518),  # 5
        (364.197, d6, None),
        (67.367, 5.37, 1.64),
        (263.198, 0.12, None),
        (54.131, 4.88, 1.72916),
        (120.235, 0.12, None),  # 10
        (44.348, 4.39, 1.51821),
        (75.268, 6.53, None),
        (226.418, 8.99, 1.80518),
        (30.668, 13.39, None),
        (67.029, 12.12, 1.6223),  # 15
        (-126.95, 0.39, None),
        (91.585, 4.88, 1.5927),
        (-55.528, 1.45, None),
        (-50.958, 1.95, 1.804),
        (49.208, 0.78, None),  # 20
        (48.151, 3.51, 1.6968),
        (85.963, d22, None),  # 22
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
