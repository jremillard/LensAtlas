"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.61 to 1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (9.466, 2.6, 1.5, 2.0, 2.119328),
    2: (4.498, 7.569, 1.721, 1.779, 2.119111),
    3: (1.0, 11.067, 2.11, 1.39, 2.118896),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.81, 1.2, 1.80518),  # 1
        (16.129, 1.3, None),
        (22.297, 3.8, 1.713),
        (-65.151, d4, None),
        (-57.191, 1.0, 1.713),  # 5
        (8.421, 1.8, None),
        (8.465, 2.2, 1.84666),
        (9.83, d8, None),
        (0.0, d9, None),
        (9.231, 3.6, 1.7725),  # 10
        (-26.549, 1.9, None),
        (-9.52, 2.8, 1.80518),
        (11.086, 0.9, None),
        (158.556, 2.7, 1.7725),
        (-12.13, 0.1, None),  # 15
        (12.569, 3.4, 1.7725),
        (-567.082, d17, None),
        (0.0, 8.6, 1.5168),
        (0.0, d19, None),  # 19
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
