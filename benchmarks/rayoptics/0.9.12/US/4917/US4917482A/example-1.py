"""Zoom lens, 14 elements, 36.04 to 102 mm, f/4.1 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d22, d26
    1: (1.15, 16.35, 8.666, 37.77152),
    2: (6.737, 12.585, 11.367, 36.85359),
    3: (13.41, 3.636, 14.736, 47.99201),
    4: (17.754, 2.5, 9.0, 56.19709),
}


def rows(d5, d11, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (47.706, 1.8, 1.80518),  # 1
        (30.62, 6.551, 1.6516),
        (78.922, 0.1, None),
        (38.144, 5.086, 1.58913),
        (186.794, d5, None),  # 5
        (56.199, 1.2, 1.83481),
        (15.503, 4.469, None),
        (-36.69, 1.1, 1.6968),
        (19.268, 2.702, None),
        (25.58, 2.512, 1.80518),  # 10
        (322.068, d11, None),
        (38.467, 2.242, 1.834),
        (-151.719, 0.1, None),
        (20.598, 2.2, 1.7725),
        (67.722, 0.604, None),  # 15
        (-209.931, 1.0, 1.80518),
        (37.63, 4.7, None),
        (100.585, 1.2, 1.834),
        (13.775, 4.038, 1.48749),
        (-40.975, 0.266, None),  # 20
        (268.089, 2.2, 1.54072),
        (-32.718, d22, None),
        (-135.195, 1.3, 1.8061),
        (30.293, 0.608, None),
        (29.216, 3.589, 1.58144),  # 25
        (-187.63, d26, None),  # 26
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
