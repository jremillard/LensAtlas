"""Eyepiece, 5 elements, 63.235 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d12
    1: (2.73, 3.75, 1.6),
    2: (5.74, 0.73, 1.6),
    3: (0.74, 5.62, 1.6),
}


def rows(d2, d6, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-70.0, 0.8, 1.74077),  # 1
        (116.372, d2, None),
        (-100.0, 2.27, 1.883),
        (-33.3, 0.2, None),
        (47.48, 3.41, 1.8044),  # 5
        (-62.24, d6, None),
        (-69.147, 0.8, 1.78472),
        (82.0, 1.18, None),
        (0.0, 81.09, 1.51633),
        (0.0, 1.0, None),  # 10
        (78.0, 3.5, 1.80518),
        (0.0, d12, None),  # 12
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
