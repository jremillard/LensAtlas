"""Zoom lens, 15 elements, 82 to 200 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d17, d26
    1: (3.52, 42.17, 16.71, 46.415992),
    2: (47.58, 2.78, 12.04, 46.421288),
}


def rows(d7, d12, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (105.166, 9.2, 1.497),  # 1
        (539.065, 0.6, None),
        (98.109, 4.0, 1.72825),
        (72.975, 27.0, None),
        (120.89, 9.0, 1.713),  # 5
        (-260.958, 3.3, 1.80518),
        (-4240.016, d7, None),
        (-583.1, 2.0, 1.7725),
        (59.703, 6.0, None),
        (-68.719, 2.0, 1.6968),  # 10
        (57.394, 5.6, 1.84666),
        (-7258.267, d12, None),
        (364.441, 4.0, 1.6968),
        (-138.922, 0.3, None),
        (449.689, 7.0, 1.6485),  # 15
        (-48.81, 2.2, 1.72047),
        (-309.014, d17, None),
        (54.738, 5.7, 1.497),
        (-897.175, 0.4, None),
        (30.423, 6.3, 1.48749),  # 20
        (118.369, 2.5, 1.80518),
        (65.559, 9.5, None),
        (97.853, 3.5, 1.804),
        (23.714, 36.5, None),
        (56.123, 6.0, 1.48749),  # 25
        (-166.084, d26, None),  # 26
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
print(json.dumps(out))
