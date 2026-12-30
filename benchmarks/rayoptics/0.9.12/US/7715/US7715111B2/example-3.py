"""Zoom projection lens, 15 elements, focal length 1 to 1.315. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d18, d20, d27, d31
    1: (0.521, 0.01, 0.626, 0.096, 0.01, -0.0008647826),
    2: (0.17, 0.2, 0.019, 0.584, 0.289, -0.001127858),
}


def rows(d8, d13, d18, d20, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (2.742, 0.267, 1.713),  # 1
        (14.859, 0.019, None),
        (2.397, 0.106, 1.4875),
        (0.999, 0.335, None),
        (352.04, 0.058, 1.497),  # 5
        (1.18, 0.379, None),
        (-1.277, 0.086, 1.4875),
        (-5.934, d8, None),
        (-19.078, 0.086, 1.8061),
        (1.191, 0.389, 1.6779),  # 10
        (-2.092, 0.004, None),
        (1.881, 0.165, 1.7725),
        (52.34, d13, None),
        (1.1, 0.242, 1.67),
        (-9.21, 0.031, None),  # 15
        (-12.627, 0.044, 1.5814),
        (0.824, 0.211, None),
        (0.0, d18, None),
        (3.397, 0.081, 1.5163),
        (-3.797, d20, None),  # 20
        (2.902, 0.058, 1.4875),
        (1.075, 0.187, None),
        (-0.659, 0.046, 1.7174),
        (2.077, 0.217, 1.497),
        (-0.953, 0.043, None),  # 25
        (6.819, 0.224, 1.618),
        (-1.274, d27, None),
        (2.056, 0.2, 1.8061),
        (-8.577, 0.393, None),
        (0.0, 0.908, 1.5163),  # 30
        (0.0, d31, None),  # 31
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
print(json.dumps(out))
