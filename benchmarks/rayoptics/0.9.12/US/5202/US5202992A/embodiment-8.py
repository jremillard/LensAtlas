"""Zoom lens, 13 elements, 9.27 to 52.8 mm, f/1.44 to 1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d24
    1: (1.1, 25.6, 16.529, 2.185, 4.78),
    2: (14.0, 12.7, 14.429, 4.3, 4.782476),
    3: (25.7, 1.0, 16.55, 2.1692, 4.780926),
}

ASPHERES = {  # surface: K
    19: (-0.758103,),
    21: (-1.69524,),
}  # fmt: skip


def rows(d5, d10, d14, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (93.93, 1.1, 1.80518),  # 1
        (37.243, 5.3, 1.51633),
        (-81.993, 0.2, None),
        (29.427, 3.0, 1.60311),
        (85.743, d5, None),  # 5
        (48.485, 0.7, 1.713),
        (11.768, 3.7, None),
        (-15.35, 0.7, 1.6968),
        (17.516, 2.2, 1.84666),
        (-137.397, d10, None),  # 10
        (64.443, 3.6, 1.6968),
        (-20.969, 1.3, None),
        (-15.144, 1.5, 1.583),
        (-30.549, d14, None),
        (-87.027, 1.4, 1.583),  # 15
        (17.154, 0.5, None),
        (18.594, 5.5, 1.48749),
        (-19.521, 0.2, None),
        (19.881, 4.0, 1.492),
        (-58.26, d20, None),  # 20
        (-40.0, 2.0, 1.583),
        (-42.928, 6.7, None),
        (0.0, 6.2, 1.51633),
        (0.0, d24, None),  # 24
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
        if i in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
