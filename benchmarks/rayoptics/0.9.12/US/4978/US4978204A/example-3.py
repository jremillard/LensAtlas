"""Zoom lens, 11 elements, 39 to 102 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d14, d20
    1: (3.2, 6.84, 13.13, 8.821178),
    2: (9.41, 5.96, 5.68, 29.801307),
    3: (14.71, 4.97, 2.03, 48.319416),
}


def rows(d6, d9, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-107.0, 1.5, 1.834),  # 1
        (38.413, 0.0, None),
        (38.413, 5.23, 1.51633),
        (-40.606, 0.1, None),
        (29.795, 3.04, 1.62041),  # 5
        (135.495, d6, None),
        (-26.035, 1.2, 1.83481),
        (20.155, 3.29, 1.80518),
        (-89.454, d9, None),
        (60.814, 6.7, 1.51821),  # 10
        (-11.768, 1.35, 1.80518),
        (-22.113, 0.1, None),
        (140.662, 2.0, 1.58913),
        (-36.015, d14, None),
        (-135.273, 2.99, 1.80518),  # 15
        (-25.386, 2.49, None),
        (-25.912, 1.3, 1.834),
        (179.516, 4.34, None),
        (-14.965, 1.4, 1.7725),
        (-49.329, d20, None),  # 20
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
