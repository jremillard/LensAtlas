"""Zoom lens, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (7.8053, 8.1266),
    2: (2.1, 35.7398),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (12.21783, 1.6, 1.60362),  # 1
        (36.05031, 0.6728, None),
        (-12.88986, 1.6631, 1.8061),
        (11.81147, 3.8063, 1.48749),
        (-11.81147, 0.8578, None),  # 5
        (29.4788, 1.85, 1.60311),
        (-17.25729, 1.2, None),
        (0.0, d8, None),
        (-31.18947, 2.1, 1.8061),
        (-12.68006, 1.2808, None),  # 10
        (-12.68006, 0.84, 1.7859),
        (-146.78099, 2.6603, None),
        (-9.60336, 0.9303, 1.757),
        (-20.57875, d14, None),  # 14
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
print(json.dumps(out))
