"""Zoom lens, 15 elements, 1 to 11.51 mm, f/1.65 to 2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.05  # no value depends on it

POSITIONS = {  # d11, d17, d19, d36
    1: (0.16, 3.0, 1.17, 1.332964),
    2: (2.54, 0.48, 1.31, 1.331537),
    3: (3.33, 0.7, 0.29, 1.347589),
}


def rows(d11, d17, d19, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (38.7375, 0.2626, 1.60311),  # 1
        (12.2336, 0.7002, None),
        (0.0, 0.2101, 1.523),
        (0.0, 0.5777, 1.4165),
        (0.0, 0.2101, 1.523),  # 5
        (0.0, 0.1751, None),
        (7.7081, 0.2451, 1.84666),
        (3.9667, 1.1028, 1.60311),
        (-19.8893, 0.035, None),
        (3.7864, 0.6127, 1.7725),  # 10
        (10.5603, d11, None),
        (8.0018, 0.1225, 1.7725),
        (1.1709, 0.5094, None),
        (-5.315, 0.105, 1.713),
        (1.9159, 0.1663, None),  # 15
        (2.0181, 0.3501, 1.84666),
        (13.0216, d17, None),
        (-2.4853, 0.14, 1.713),
        (-32.276, d19, None),
        (0.0, 0.3501, None),  # 20
        (10.0139, 0.5252, 1.51823),
        (-3.4547, 0.0263, None),
        (4.9535, 0.4726, 1.60311),
        (-11.3311, 0.0263, None),
        (3.804, 0.3676, 1.51633),  # 25
        (24.4906, 0.1838, None),
        (-5.1796, 0.14, 1.80518),
        (10.8253, 1.14, None),
        (3.5539, 0.4201, 1.51633),
        (-10.1088, 0.0263, None),  # 30
        (1.8311, 0.1751, 1.84666),
        (1.4193, 0.1663, None),
        (2.5917, 0.3676, 1.48749),
        (6.8372, 0.8753, None),
        (0.0, 0.8753, 1.51633),  # 35
        (0.0, d36, None),  # 36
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
