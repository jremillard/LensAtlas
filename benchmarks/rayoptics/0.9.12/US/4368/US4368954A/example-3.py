"""Zoom lens, 13 elements, 9.228 to 43.839 mm, f/1.26 to 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (1.495, 20.976, 7.32, 9.090557),
    2: (14.24, 15.134, 7.32, 9.09043),
    3: (20.089, 2.396, 7.32, 9.090317),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (84.146, 2.0, 1.80518),  # 1
        (35.583, 7.87, 1.58913),
        (-103.996, 0.1, None),
        (27.917, 4.07, 1.58913),
        (95.165, d5, None),  # 5
        (363.049, 0.9, 1.6935),
        (12.195, 2.61, None),
        (-16.671, 0.9, 1.6935),
        (13.785, 2.79, 1.80518),
        (-7680.848, d10, None),  # 10
        (40.338, 5.19, 1.62374),
        (-18.085, 0.9, 1.80518),
        (-42.664, d13, None),
        (0.0, 1.68, None),
        (17.194, 3.77, 1.7725),  # 15
        (198.428, 3.27, None),
        (-20.139, 3.01, 1.80518),
        (68.329, 3.11, None),
        (100.766, 4.56, 1.65844),
        (-19.422, 0.21, None),  # 20
        (18.996, 3.68, 1.7725),
        (-50.617, 1.81, None),
        (-17.626, 0.8, 1.84666),
        (-181.929, d24, None),  # 24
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
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
