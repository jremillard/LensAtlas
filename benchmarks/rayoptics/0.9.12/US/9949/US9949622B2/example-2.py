"""Endoscope objective, 9 elements, 0.71 mm, f/3.54 to 3.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.035  # no value depends on it

POSITIONS = {  # d7, d9
    1: (0.21, 1.32),
    2: (0.75, 0.78),
}


def rows(d7, d9):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.41, 1.883),  # 1
        (1.148, 0.52, None),
        (0.0, 0.62, 1.521),
        (0.0, 0.21, None),
        (-5.04, 0.21, 1.883),  # 5
        (1.37, 0.78, 1.84666),
        (-10.799, d7, None),
        (1.394, 0.41, 1.48749),
        (1.623, d9, None),
        (-4.845, 0.83, 1.64769),  # 10
        (-0.94, 0.21, 1.883),
        (-2.618, 0.06, None),
        (0.0, 0.0, None),
        (0.0, 0.87, 1.48749),
        (-2.246, 0.06, None),  # 15
        (5.696, 0.67, 1.48749),
        (-1.477, 0.31, 1.92286),
        (-2.201, 3.62, None),  # 18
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
print(json.dumps(out))
