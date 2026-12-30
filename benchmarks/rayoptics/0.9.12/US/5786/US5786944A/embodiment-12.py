"""Zoom lens, 7 elements, 82 to 158 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (5.429, 17.23, 29.269175),
    2: (18.174, 7.079, 51.764929),
    3: (23.493, 1.0, 75.950266),
}


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (36.656, 5.13, 1.708),  # 1
        (-120.408, 0.86, None),
        (-132.51, 1.0, 1.74),
        (75.976, d4, None),
        (-34.22, 1.0, 1.48749),  # 5
        (-73.401, 12.9, None),
        (0.0, 5.68, None),
        (159.548, 2.58, 1.77),
        (-24.967, 0.9, None),
        (-21.289, 0.95, 1.84666),  # 10
        (-34.151, d11, None),
        (-29.184, 1.48, 1.7985),
        (-20.039, 0.1, None),
        (-21.828, 0.95, 1.7545),
        (2732.017, d15, None),  # 15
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
