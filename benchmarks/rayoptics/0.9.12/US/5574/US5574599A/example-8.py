"""Zoom lens, 8 elements, 39.14 to 104.74 mm, f/4.1 to 8.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (21.04, 13.83, 18.859657),
    2: (13.81, 12.54, 26.376879),
    3: (0.79, 7.13, 67.09312),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-171.489, 1.3, 1.7859),  # 1
        (20.726, 2.71, None),
        (24.59, 3.2, 1.80518),
        (68.864, d4, None),
        (46.91, 2.7, 1.48749),  # 5
        (-47.708, 0.15, None),
        (16.847, 5.27, 1.51633),
        (74.377, 0.78, None),
        (-62.237, 5.19, 1.84666),
        (19.121, 0.46, None),  # 10
        (31.255, 3.2, 1.68893),
        (-31.255, d12, None),
        (-34.517, 2.5, 1.74077),
        (-21.169, 5.31, None),
        (-16.837, 1.25, 1.713),  # 15
        (-73.193, d16, None),  # 16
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
