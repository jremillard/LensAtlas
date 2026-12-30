"""Zoom lens, 13 elements, 9.27 to 52.74 mm, f/1.44 to 1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d24
    1: (1.1, 25.6, 16.527, 2.0, 4.78),
    2: (14.0, 12.7, 14.287, 4.24, 4.775356),
    3: (25.7, 1.0, 16.527, 2.0, 4.77826),
}

ASPHERES = {  # surface: K
    19: (-0.670206,),
    21: (0.205496,),
}  # fmt: skip


def rows(d5, d10, d14, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (92.91, 1.1, 1.80518),  # 1
        (37.435, 5.3, 1.51633),
        (-83.892, 0.2, None),
        (29.791, 3.0, 1.60311),
        (89.158, d5, None),  # 5
        (50.0, 0.7, 1.713),
        (11.9, 3.7, None),
        (-15.467, 0.7, 1.6968),
        (17.625, 2.2, 1.84666),
        (-147.259, d10, None),  # 10
        (62.009, 3.6, 1.6968),
        (-20.512, 1.3, None),
        (-15.057, 1.5, 1.583),
        (-32.146, d14, None),
        (-83.553, 1.4, 1.583),  # 15
        (17.329, 0.5, None),
        (18.73, 5.5, 1.48749),
        (-19.298, 0.2, None),
        (19.71, 4.0, 1.492),
        (-72.807, d20, None),  # 20
        (-40.0, 2.0, 1.583),
        (-38.124, 6.89, None),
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
