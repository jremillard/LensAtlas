"""Zoom lens, 8 elements, 39.15 to 104.75 mm, f/4.14 to 8.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (21.8, 12.16, 19.626578),
    2: (14.51, 10.77, 27.340322),
    3: (0.8, 6.35, 66.341689),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-139.371, 1.35, 1.79952),  # 1
        (21.524, 2.47, None),
        (25.407, 3.2, 1.80518),
        (81.567, d4, None),
        (46.286, 2.7, 1.48749),  # 5
        (-46.286, 0.15, None),
        (16.812, 4.75, 1.51633),
        (72.069, 0.76, None),
        (-64.911, 5.9, 1.84666),
        (19.241, 0.48, None),  # 10
        (32.267, 3.54, 1.69895),
        (-32.267, d12, None),
        (-33.112, 2.5, 1.69895),
        (-20.889, 5.95, None),
        (-16.995, 1.2, 1.713),  # 15
        (-72.147, d16, None),  # 16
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
