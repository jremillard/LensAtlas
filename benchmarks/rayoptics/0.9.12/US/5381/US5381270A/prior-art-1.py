"""Zoom lens, 8 elements, 41.35 to 68.45 mm, f/3.8 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (19.185, 8.601632),
    2: (13.255, 18.989397),
    3: (5.0, 42.931876),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (20.697, 2.5, 1.65844),  # 1
        (59.828, 2.0, None),
        (-28.495, 2.5, 1.834),
        (28.332, 0.7, None),
        (48.125, 4.55, 1.80518),  # 5
        (21.419, 7.1, 1.8061),
        (-25.109, 0.2, None),
        (41.523, 2.0, 1.58913),
        (225.907, d9, None),
        (-123.128, 2.4, 1.79952),  # 10
        (-25.427, 0.1, None),
        (-49.227, 1.5, 1.7859),
        (141.008, 5.0, None),
        (-15.852, 1.2, 1.7725),
        (-37.004, d15, None),  # 15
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
