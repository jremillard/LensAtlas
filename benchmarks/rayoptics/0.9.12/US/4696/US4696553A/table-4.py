"""Zoom lens, 15 elements, 1 to 6.41 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d28
    1: (0.139, 1.569, 0.297, 1.182, 0.9711878),
    2: (2.152, 1.086, 1.526, 0.436, 0.9737736),
    3: (2.596, 0.114, 2.842, 0.091, 0.9822619),
}


def rows(d5, d10, d14, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (9.503, 0.18, 1.80518),  # 1
        (3.898, 1.0, 1.51633),
        (-8.368, 0.01, None),
        (3.594, 0.45, 1.6968),
        (6.631, d5, None),  # 5
        (13.096, 0.09, 1.7725),
        (1.366, 0.34, None),
        (-2.808, 0.09, 1.7725),
        (1.396, 0.36, 1.84666),
        (-7.638, d10, None),  # 10
        (2.34, 0.55, 1.7725),
        (-1.606, 0.09, 1.84666),
        (-13.579, 0.09, None),
        (0.0, d14, None),
        (-1.79, 0.09, 1.7725),  # 15
        (29.506, d16, None),
        (15.695, 0.36, 1.6968),
        (-2.547, 0.01, None),
        (2.956, 0.36, 1.6968),
        (-33.467, 0.01, None),  # 20
        (2.159, 0.32, 1.6968),
        (5.737, 0.31, None),
        (-2.844, 0.09, 1.80518),
        (2.891, 0.18, None),
        (20.02, 0.36, 1.51633),  # 25
        (-5.733, 0.01, None),
        (2.588, 0.36, 1.51633),
        (-2.716, d28, None),  # 28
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
