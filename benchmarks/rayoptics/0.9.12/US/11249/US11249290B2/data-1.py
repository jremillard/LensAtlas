"""Zoom lens, 11 elements, 13.93 to 55.25 mm, f/5.6 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d16, d20
    1: (0.78, 12.12, 9.8, 2.4),
    2: (12.15, 0.75, 3.0, 9.2),
}


def rows(d5, d10, d16, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (19.782, 1.32, 1.60311),  # 1
        (2395.86, 0.15, None),
        (11.988, 0.45, 1.85478),
        (8.835, 1.49, 1.48749),
        (18.845, d5, None),  # 5
        (33.781, 0.4, 1.83481),
        (12.163, 0.85, None),
        (-12.234, 0.4, 1.83481),
        (15.588, 1.07, 1.95906),
        (-311.585, d10, None),  # 10
        (0.0, 0.2, None),
        (23.038, 2.08, 1.48749),
        (-4.549, 0.4, 1.91082),
        (-8.641, 1.36, None),
        (80.454, 1.3, 1.48749),  # 15
        (-9.027, d16, None),
        (-9.854, 0.95, 1.72825),
        (-6.514, 1.79, None),
        (-5.228, 0.4, 1.7725),
        (-35.753, d20, None),  # 20
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, None),  # 22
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
