"""Zoom lens, 10 elements, 7.2 to 21 mm, f/2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d10, d20, d22
    1: (3.57, 24.43, 0.88, -0.005006253),
    2: (13.77, 10.12, 4.98, 0.004893959),
    3: (16.15, 3.08, 9.65, -0.001941127),
}


def rows(d4, d10, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (35.284, 1.39, 1.80518),  # 1
        (23.039, 0.37, None),
        (27.427, 3.34, 1.62374),
        (-248.837, d4, None),
        (39.943, 0.99, 1.83481),  # 5
        (7.067, 2.58, None),
        (-18.771, 0.99, 1.7725),
        (49.642, 0.12, None),
        (16.139, 2.77, 1.84666),
        (-73.668, d10, None),  # 10
        (-315.129, 1.87, 1.6968),
        (-26.062, 1.71, None),
        (15.927, 2.49, 1.8061),
        (-79.506, 0.32, None),
        (-28.702, 1.09, 1.84666),  # 15
        (28.702, 3.47, None),
        (25.49, 1.19, 1.80518),
        (12.854, 0.33, None),
        (19.777, 2.57, 1.7725),
        (-19.777, d20, None),  # 20
        (0.0, 23.0, 1.49782),
        (0.0, d22, None),  # 22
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
