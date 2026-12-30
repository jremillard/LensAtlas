"""Zoom lens, 12 elements, 72 to 203 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (1.5, 49.045, 0.3, 39.17043),
    2: (30.76, 18.585, 1.5, 39.02014),
    3: (36.664, 0.3, 13.881, 38.97265),
}


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (87.504, 3.0, 1.7847),  # 1
        (57.456, 12.806, 1.4875),
        (-576.167, 0.3, None),
        (110.904, 3.5, 1.4875),
        (-1960.632, d5, None),  # 5
        (-829.304, 2.0, 1.691),
        (84.246, 3.075, None),
        (-91.582, 2.0, 1.7433),
        (29.357, 4.7555, 1.8467),
        (80.962, d10, None),  # 10
        (76.817, 2.0, 1.8467),
        (36.571, 6.287, 1.6667),
        (-118.534, d13, None),
        (25.919, 7.0, 1.4875),
        (-154.92, 2.0, 1.8042),  # 15
        (92.608, 39.753, None),
        (-17.481, 2.0, 1.8042),
        (-37.44, 2.029, None),
        (251.831, 2.452, 1.7495),
        (-69.558, d20, None),  # 20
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
