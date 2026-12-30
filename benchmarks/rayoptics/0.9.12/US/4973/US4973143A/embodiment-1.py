"""Zoom lens, 8 elements, 7.5 to 21 mm, f/2.8 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.39  # no value depends on it

POSITIONS = {  # d6, d7, d17
    1: (35.067, 9.63, 8.494197),
    2: (14.039, 6.71, 11.41399),
    3: (2.0, 1.0, 17.12388),
}


def rows(d6, d7, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (23.0634, 2.0, 1.6968),  # 1
        (12.4405, 5.0, None),
        (296.6035, 1.2, 1.6968),
        (19.3348, 1.1585, None),
        (14.887, 3.0, 1.6727),  # 5
        (28.1741, d6, None),
        (0.0, d7, None),
        (10.7625, 8.9766, 1.6968),
        (-499.0286, 0.7432, None),
        (-12.4986, 0.9165, 1.72825),  # 10
        (-31.3845, 2.9753, None),
        (75.6562, 1.6403, 1.72825),
        (8.7092, 1.0, None),
        (60.7969, 2.0, 1.6968),
        (-24.9633, 0.1583, None),  # 15
        (9.9638, 6.2952, 1.6968),
        (60.0, d17, None),  # 17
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
