"""Zoom lens, 14 elements, 144.75 to 76.852 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (35.274, 1.543, 11.035, 41.739622),
    2: (23.785, 19.93, 4.137, 41.789908),
    3: (8.458, 32.757, 6.637, 41.817227),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (125.481, 5.67, 1.62041),  # 1
        (-356.821, 0.35, None),
        (108.681, 6.08, 1.62041),
        (-291.731, 3.78, 1.7552),
        (179.863, d5, None),  # 5
        (-155.584, 2.1, 1.50378),
        (48.282, 5.77, None),
        (-62.366, 2.1, 1.48749),
        (47.373, 3.78, 1.80518),
        (119.176, d10, None),  # 10
        (89.052, 2.89, 1.84666),
        (56.498, 5.27, 1.5713),
        (-217.669, d13, None),
        (47.702, 5.15, 1.617),
        (-1657.732, 0.55, None),  # 15
        (49.122, 8.03, 1.617),
        (-43.869, 2.08, 1.79952),
        (44.133, 20.47, None),
        (277.752, 4.87, 1.6393),
        (-40.774, 9.41, None),  # 20
        (-29.245, 2.37, 1.6393),
        (-536.761, 2.98, None),
        (85.973, 3.19, 1.6968),
        (316.952, d24, None),  # 24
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
