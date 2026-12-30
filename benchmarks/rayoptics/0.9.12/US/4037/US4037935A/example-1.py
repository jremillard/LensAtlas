"""Telephoto lens, 5 elements, 359.5 to 400 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9
    1: (170.66, 129.0937),
    2: (192.69, 107.0685),
}


def rows(d6, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (269.35, 15.0, 1.43387),  # 1
        (-167.16, 0.57, None),
        (-175.34, 5.0, 1.8061),
        (-582.43, 0.5, None),
        (221.05, 11.0, 1.48749),  # 5
        (-1181.46, d6, None),
        (78.47, 4.0, 1.70154),
        (612.19, 2.5, 1.713),
        (54.91, d9, None),  # 9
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
print(json.dumps(out))
