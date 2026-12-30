"""Macro lens, 8 elements, 51.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d16
    1: (1e10, 3.291, 0.99, 38.52137),
    2: (134.806, 7.152, 4.715, 56.87992),
    3: (81.6324, 7.127, 8.399, 74.5372),
}


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (148.9792, 2.5631, 1.72916),  # 1
        (-100.8477, 0.135, None),
        (19.6669, 3.1449, 1.7725),
        (46.5278, 1.0165, None),
        (370.0493, 1.2822, 1.58267),  # 5
        (16.1179, d6, None),
        (0.0, 3.0, None),
        (-17.9561, 2.0, 1.7552),
        (-359.33, 4.0, 1.7725),
        (-21.1552, 0.165, None),  # 10
        (58.776, 3.2747, 1.7725),
        (-74.8374, d12, None),
        (-303.7594, 1.5, 1.51633),
        (34.8188, 1.8245, None),
        (-379.9382, 2.5841, 1.56732),  # 15
        (-57.1724, d16, None),  # 16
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
