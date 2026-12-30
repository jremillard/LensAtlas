"""Zoom lens, 13 elements, 101 to 194 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d22
    1: (2.812, 29.314, 3.744, 54.48116),
    2: (18.19, 13.176, 4.503, 54.42104),
    3: (24.58, 0.3, 10.99, 54.38408),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (70.981, 3.0, 1.7847),  # 1
        (45.725, 10.0, 1.5101),
        (-190.826, 0.3, None),
        (77.534, 3.5, 1.5101),
        (115.121, d5, None),  # 5
        (-366.358, 3.829, 1.8467),
        (-49.175, 2.0, 1.691),
        (61.777, 3.961, None),
        (-53.09, 2.0, 1.6583),
        (255.263, d10, None),  # 10
        (93.727, 6.429, 1.5638),
        (-35.861, 2.0, 1.7847),
        (-71.255, d13, None),
        (74.385, 2.629, 1.5101),
        (259.362, 0.3, None),  # 15
        (26.413, 5.653, 1.5101),
        (366.1, 2.0, 1.8061),
        (43.497, 27.063, None),
        (112.212, 2.615, 1.6727),
        (-77.326, 6.977, None),  # 20
        (-24.455, 2.0, 1.7725),
        (-97.188, d22, None),  # 22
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
