"""Zoom lens, 6 elements, 7.2 to 14.311 mm, f/3.51 to 4.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (15.76, 1.0, 3.968573),
    2: (9.72917, 7.03083, 3.292624),
    3: (5.54094, 11.21906, 3.56546),
}


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (37.7058, 2.2, 1.80518),  # 1
        (-118.7295, 1.0, 1.713),
        (9.5064, d3, None),
        (0.0, 0.8, None),
        (6.3386, 2.5, 1.7481),  # 5
        (-26.3063, 2.2, None),
        (-5.1115, 0.9, 1.80518),
        (9.3344, 0.6, None),
        (0.0, 2.5, 1.79631),
        (-7.0714, d10, None),  # 10
        (13.9396, 2.8, 1.58913),
        (-32.8863, 0.5, None),
        (0.0, 3.34, 1.5168),
        (0.0, d14, None),  # 14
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
print(json.dumps(out))
