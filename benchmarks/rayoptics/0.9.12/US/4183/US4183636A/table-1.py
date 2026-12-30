"""Projection zoom lens 1.9x for film, front lens group can be shifted (8 lenses). RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9
    1: (0.08, 2.425),
    2: (1.021, 1.484),
    3: (1.962, 0.543),
}


def rows(d5, d9):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (5.114, 0.1, 1.805),  # 1
        (2.687, 0.02, None),
        (2.7, 0.399, 1.691),
        (-68.78, 0.086, None),
        (0.0, d5, None),  # 5
        (-5.02, 0.066, 1.522),
        (1.237, 0.02, None),
        (1.249, 0.14, 1.722),
        (1.801, d9, None),
        (1.434, 0.239, 1.603),  # 10
        (-5.991, 0.007, None),
        (0.788, 0.322, 1.641),
        (3.784, 0.126, None),
        (-4.646, 0.386, 1.805),
        (0.422, 0.193, None),  # 15
        (0.714, 0.199, 1.784),
        (-1.768, 0.4345537, None),  # 17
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
