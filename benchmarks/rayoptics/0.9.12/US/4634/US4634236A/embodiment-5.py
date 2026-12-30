"""Zoom lens, 10 elements, 28.8 to 82.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d19
    1: (0.7, 25.841, 2.8, 37.649499),
    2: (8.668, 16.373, 11.363, 37.649243),
    3: (28.341, 1.2, 34.0, 37.647997),
}


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (98.268, 1.7, 1.80518),  # 1
        (56.851, 6.3, 1.816),
        (7199.94, d3, None),
        (104.813, 1.2, 1.863),
        (16.825, 7.2, None),  # 5
        (-89.707, 1.4, 1.618),
        (61.672, 0.1, None),
        (28.752, 3.8, 1.76182),
        (261.922, d9, None),
        (26.962, 3.0, 1.757),  # 10
        (262.764, 3.5, None),
        (19.367, 3.0, 1.6968),
        (52.037, 1.5, None),
        (-118.613, 3.0, 1.84666),
        (17.328, 2.0, None),  # 15
        (83.571, 2.5, 1.62588),
        (-29.69, d17, None),
        (51.277, 2.5, 1.62588),
        (92.269, d19, None),  # 19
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
