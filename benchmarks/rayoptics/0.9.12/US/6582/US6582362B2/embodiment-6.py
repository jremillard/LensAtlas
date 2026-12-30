"""Endoscope objective, 5 elements, 1.07 to 1.16 mm, f/8.14 to 8.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.054  # no value depends on it

POSITIONS = {  # d7, d10, d11
    1: (0.6, 0.96, -0.0943989),
    2: (0.1, 1.46, 0.1235382),
}


def rows(d7, d10, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.5, 1.51633),  # 1
        (0.5, 0.45, None),
        (0.0, 0.03, None),
        (0.0, 0.6, 1.883),
        (-1.5, 0.4, None),  # 5
        (2.5, 0.6, 1.6968),
        (-8.0, d7, None),
        (7.8431, 0.7, 1.6968),
        (-3.346, 0.4, 1.78472),
        (-5.7819, d10, None),  # 10
        (0.0, d11, None),  # 11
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
