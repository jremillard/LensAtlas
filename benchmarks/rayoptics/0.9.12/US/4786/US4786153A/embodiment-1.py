"""Macro lens, 8 elements, 51.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d16
    1: (1e10, 3.291, 0.99, 38.49998),
    2: (135.808, 7.016, 3.412, 59.33028),
    3: (81.6874, 6.016, 7.868, 75.5488),
}


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (71.9126, 2.5631, 1.72916),  # 1
        (-171.0158, 0.135, None),
        (19.7855, 3.1449, 1.7725),
        (34.9886, 0.76, None),
        (93.2117, 1.2822, 1.58267),  # 5
        (16.3528, d6, None),
        (0.0, 3.0, None),
        (-18.8909, 3.0858, 1.7552),
        (206.0456, 5.0491, 1.7725),
        (-23.1076, 0.165, None),  # 10
        (47.717, 3.2747, 1.7725),
        (-139.1554, d12, None),
        (-377.3011, 1.5, 1.51633),
        (31.4655, 1.6, None),
        (315.7777, 2.6094, 1.58267),  # 15
        (-73.0544, d16, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
