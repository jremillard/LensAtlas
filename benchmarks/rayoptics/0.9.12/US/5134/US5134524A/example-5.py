"""Zoom lens, 13 elements, 1 to 5.56 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d25
    1: (0.1, 1.3, 0.67, 0.8972474),
    2: (1.84, 0.57, 0.49, 1.084707),
    3: (2.86, 0.14, 0.96, 0.6167325),
}


def rows(d5, d10, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (9.35, 0.139, 1.80518),  # 1
        (3.616, 0.526, 1.51633),
        (-11.787, 0.021, None),
        (3.011, 0.354, 1.65844),
        (11.186, d5, None),  # 5
        (3.666, 0.086, 1.834),
        (0.772, 0.258, None),
        (-0.909, 0.086, 1.51835),
        (1.309, 0.247, 1.84666),
        (-5.468, d10, None),  # 10
        (0.0, 0.14, None),
        (4.106, 0.311, 1.71299),
        (-1.894, 0.075, None),
        (-1.36, 0.086, 1.84666),
        (-2.814, 0.016, None),  # 15
        (1.578, 0.204, 1.51633),
        (2.884, d17, None),
        (3.806, 0.086, 1.80518),
        (1.644, 0.078, None),
        (5.784, 0.268, 1.62299),  # 20
        (-2.107, 0.016, None),
        (1.982, 0.258, 1.51633),
        (0.0, 0.537, None),
        (0.0, 0.645, 1.51633),
        (0.0, d25, None),  # 25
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
