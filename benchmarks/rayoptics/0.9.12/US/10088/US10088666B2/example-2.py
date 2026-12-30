"""Endoscope zoom objective, 8 elements, 1 to 1.39 mm, f/10.2 to 13.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14
    1: (1.244, 0.081),
    2: (0.027, 1.298),
}


def rows(d6, d14):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.358, 1.883),  # 1
        (1.341, 0.344, None),
        (-15.373, 0.433, 1.5927),
        (-3.355, 0.26, None),
        (-1.113, 0.727, 1.7725),  # 5
        (-1.374, d6, None),
        (0.0, 0.109, None),
        (1.315, 0.856, 1.883),
        (1.231, 0.212, None),
        (5.476, 0.269, 1.84666),  # 10
        (1.03, 0.599, 1.7725),
        (-1.845, 0.053, None),
        (-3.99, 0.269, 1.76182),
        (-8.437, d14, None),
        (3.615, 0.388, 1.51742),  # 15
        (0.0, 0.622, None),
        (0.0, 0.896, 1.51407),
        (0.0, 0.269, 1.51),
        (0.0, 0.049, None),  # 19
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
