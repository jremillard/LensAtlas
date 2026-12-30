"""Zoom lens, 18 elements, 35.9 to 101.9 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d19, d25, d30, d32
    1: (3.93, 33.96, 5.14, 4.86, 2.2, 38.720408),
    2: (6.6, 12.48, 12.14, 5.6, 13.29, 38.760723),
    3: (2.91, 1.5, 22.58, 1.1, 22.01, 38.682573),
}


def rows(d4, d11, d19, d25, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (1541.637, 1.17, 1.8044),  # 1
        (46.086, 0.14, None),
        (48.12, 2.27, 1.84666),
        (78.33, d4, None),
        (-1570.264, 0.97, 1.7725),  # 5
        (45.651, 0.176, None),
        (44.071, 2.3, 1.84666),
        (74.47, 0.85, None),
        (54.65, 0.89, 1.50378),
        (35.404, 1.31, 1.66446),  # 10
        (38.866, d11, None),
        (57.074, 0.85, 1.834),
        (38.57, 4.995, 1.6583),
        (-40.789, 0.894, 1.84666),
        (-92.304, 0.144, None),  # 15
        (50.12, 2.0, 1.48749),
        (181.14, 0.146, None),
        (33.341, 3.175, 1.48749),
        (-325.183, d19, None),
        (0.0, 3.552, None),  # 20
        (-12.882, 1.11, 1.5927),
        (-13.183, 2.387, None),
        (-418.867, 1.0, 1.741),
        (13.956, 2.96, 1.84666),
        (19.7, d25, None),  # 25
        (147.742, 1.444, 1.834),
        (-123.222, 0.2, None),
        (-68.897, 4.11, 1.497),
        (-11.325, 0.795, 1.6668),
        (-30.031, d30, None),  # 30
        (-30.781, 2.68, 1.762),
        (-22.769, d32, None),  # 32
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
