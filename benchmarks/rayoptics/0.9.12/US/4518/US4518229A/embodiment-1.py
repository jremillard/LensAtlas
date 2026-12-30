"""Telephoto lens, 10 elements, 262.32 to 295 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d18
    1: (6.0, 17.752, 96.00407),
    2: (20.034, 3.718, 96.0029),
}


def rows(d10, d15, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (147.089, 16.0, 1.4952),  # 1
        (-627.884, 0.4, None),
        (131.298, 14.0, 1.4952),
        (-624.664, 2.0, None),
        (-553.063, 3.5, 1.74),  # 5
        (308.086, 79.999, None),
        (-89.993, 1.7, 1.66608),
        (-244.956, 3.365, None),
        (625.692, 5.5, 1.5168),
        (-117.957, d10, None),  # 10
        (-2515.849, 5.5, 1.70055),
        (-65.332, 1.5, 1.58913),
        (377.26, 2.0, None),
        (-264.75, 1.059, 1.6779),
        (65.867, d15, None),  # 15
        (370.006, 1.6, 1.64769),
        (78.943, 6.0, 1.60311),
        (-90.781, d18, None),  # 18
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
print(json.dumps(out))
