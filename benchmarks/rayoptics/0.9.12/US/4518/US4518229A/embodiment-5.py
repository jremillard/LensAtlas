"""Telephoto lens, 9 elements, 345.38 to 390 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d16
    1: (9.023, 16.119, 136.55),
    2: (20.847, 4.295, 136.5485),
}


def rows(d10, d13, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (171.454, 15.001, 1.4952),  # 1
        (-455.064, 0.54, None),
        (137.385, 15.0, 1.4952),
        (-1415.648, 3.0, None),
        (-662.111, 4.0, 1.721),  # 5
        (272.436, 89.721, None),
        (-103.908, 2.0, 1.6935),
        (-200.975, 2.051, None),
        (-2014.3, 5.0, 1.5168),
        (-127.895, d10, None),  # 10
        (-220.81, 6.0, 1.7557),
        (-61.966, 2.0, 1.61762),
        (70.849, d13, None),
        (0.0, 2.0, 1.6727),
        (167.291, 6.5, 1.60311),  # 15
        (-122.822, d16, None),  # 16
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
