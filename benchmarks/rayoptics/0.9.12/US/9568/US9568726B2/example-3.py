"""Endoscope objective, 6 elements, 1.087 to 1.075 mm, f/6.09 to 6.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.054  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.2014, 0.7521),
    2: (0.5257, 0.428),
}


def rows(d4, d6):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3185, 1.883),  # 1
        (0.8075, 0.7856, None),
        (-1.4551, 0.4706, 1.883),
        (-1.7058, d4, None),
        (1.2793, 0.54, 1.883),  # 5
        (1.284, d6, None),
        (0.0, 0.1911, None),
        (2.8681, 0.695, 1.48749),
        (-3.3606, 0.7488, None),
        (2.0631, 1.27, 1.48749),  # 10
        (-1.3083, 0.425, 1.92286),
        (-2.7838, 0.19, None),
        (0.0, 0.6, 1.521),
        (0.0, 1.2918, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.01, 1.513),
        (0.0, 0.5, 1.61062),  # 17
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
