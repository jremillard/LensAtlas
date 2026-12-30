"""Zoom lens, 8 elements, 28.9 to 77.5 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16
    1: (49.9, 44.304942),
    2: (16.37, 62.386405),
    3: (2.53, 82.363987),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (239.598, 3.74, 1.6583),  # 1
        (-618.955, 0.1, None),
        (116.304, 2.0, 1.834),
        (23.78, 9.16, None),
        (412.722, 1.6, 1.79952),  # 5
        (48.455, 2.12, None),
        (38.135, 4.26, 1.84666),
        (170.176, d8, None),
        (52.131, 3.7, 1.734),
        (-99.505, 0.1, None),  # 10
        (23.81, 4.04, 1.651),
        (64.313, 2.69, None),
        (-146.487, 8.48, 1.80518),
        (21.372, 2.44, None),
        (228.382, 3.03, 1.54072),  # 15
        (-28.869, d16, None),  # 16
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
