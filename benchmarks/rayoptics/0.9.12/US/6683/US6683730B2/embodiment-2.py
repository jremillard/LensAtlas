"""Zoom lens, 9 elements, 1 to 2.11 mm, f/1.4 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d6, d19
    1: (4.606, 1.792, 1.437746),
    2: (0.856, 0.556, 2.674238),
}


def rows(d5, d6, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (13.646, 0.278, 1.834),  # 1
        (2.204, 1.261, None),
        (-6.982, 0.25, 1.48749),
        (3.271, 0.667, 1.84666),
        (14.261, d5, None),  # 5
        (0.0, d6, None),
        (-24.047, 0.417, 1.713),
        (-3.749, 0.028, None),
        (3.108, 0.683, 1.8061),
        (13.101, 0.283, None),  # 10
        (-3.279, 0.25, 1.80518),
        (6.066, 0.656, None),
        (31.476, 0.642, 1.801),
        (-3.25, 0.028, None),
        (3.693, 0.25, 1.84666),  # 15
        (1.84, 1.258, 1.497),
        (-11.324, 0.0, None),
        (0.0, 0.972, 1.49782),
        (0.0, d19, None),  # 19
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
