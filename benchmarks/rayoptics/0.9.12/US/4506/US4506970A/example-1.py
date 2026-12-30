"""Zoom lens, 12 elements, 1 to 4.753 mm, f/1.8 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (0.125, 1.489, 0.55, 1.623958),
    2: (1.081, 1.051, 0.033, 1.623392),
    3: (1.519, 0.096, 0.55, 1.622176),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (6.471, 0.15, 1.80518),  # 1
        (2.689, 0.593, 1.58913),
        (-8.183, 0.011, None),
        (2.098, 0.36, 1.58913),
        (7.249, d5, None),  # 5
        (25.887, 0.068, 1.697),
        (0.863, 0.216, None),
        (-1.191, 0.068, 1.6935),
        (1.012, 0.3, 1.80518),
        (-13.014, d10, None),  # 10
        (2.949, 0.39, 1.62374),
        (-1.374, 0.068, 1.80518),
        (-3.288, d13, None),
        (0.0, 0.563, 1.51633),
        (0.0, 0.187, None),  # 15
        (0.0, 0.21, None),
        (4.211, 0.203, 1.72342),
        (-3.553, 0.061, None),
        (-1.671, 0.103, 1.80518),
        (-2.615, 0.85, None),  # 20
        (4.574, 0.103, 1.84666),
        (1.19, 0.123, None),
        (1.526, 0.357, 1.7725),
        (-2.272, d24, None),  # 24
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
