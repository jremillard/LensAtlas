"""Zoom lens, 16 elements, 72.004 to 291.568 mm, f/4.55 to 5.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (8.0314, 40.2381, 4.7075, 34.754443),
    2: (31.6021, 25.8391, 9.8886, 34.938365),
    3: (38.9592, 3.6264, 11.6821, 62.431409),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (70.1087, 5.2305, 1.618),  # 1
        (268.6642, 0.1221, None),
        (76.5477, 2.0, 1.79504),
        (47.2802, 8.2501, 1.437),
        (-24087.04, d5, None),  # 5
        (-183.2152, 1.1277, 1.6968),
        (23.239, 5.0111, 1.84666),
        (57.0655, 2.7909, None),
        (-52.6633, 1.1, 1.7725),
        (120.6312, d10, None),  # 10
        (103.5565, 3.4005, 1.618),
        (-74.9649, d12, None),
        (44.0714, 3.2467, 1.59319),
        (1062.4861, 3.5458, None),
        (34.8256, 4.0355, 1.603),  # 15
        (-137.843, 1.2818, 1.95),
        (27.2979, 3.8384, 1.59319),
        (-368.7874, 2.0, None),
        (-161.6023, 1.1, 1.6968),
        (18.2886, 2.7858, 1.90265),  # 20
        (31.9177, 16.0981, None),
        (0.0, 1.0, None),
        (41.9893, 2.0, 1.80518),
        (148.519, 12.76, None),
        (38.5732, 3.2895, 1.60342),  # 25
        (-25.6847, 1.0, 1.83481),
        (37.7248, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
