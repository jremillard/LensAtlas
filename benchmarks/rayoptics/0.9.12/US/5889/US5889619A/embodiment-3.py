"""Zoom lens, 14 elements, 13 to 65 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.65  # no value depends on it

POSITIONS = {  # d5, d11, d14, d29
    1: (1.6, 58.38, 2.5, 0.0),
    2: (35.61, 18.85, 8.02, 0.0),
    3: (55.92, 2.47, 4.09, 0.0),
}


def rows(d5, d11, d14, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (143.585, 2.2, 1.834),  # 1
        (61.583, 13.66, 1.48749),
        (-408.267, 0.15, None),
        (60.607, 11.45, 1.48749),
        (2282.659, d5, None),  # 5
        (197.641, 1.8, 1.804),
        (19.836, 7.96, None),
        (-101.851, 1.5, 1.7725),
        (67.48, 0.69, None),
        (35.651, 5.0, 1.84666),  # 10
        (227.982, d11, None),
        (-31.62, 1.5, 1.60311),
        (0.0, 2.6, 1.74077),
        (-117.975, d14, None),
        (0.0, 1.0, None),  # 15
        (52.73, 3.35, 1.84666),
        (-89.526, 1.89, None),
        (-35.695, 1.8, 1.8044),
        (29.266, 2.3, None),
        (66.093, 4.38, 1.60311),  # 20
        (-61.571, 10.07, None),
        (64.175, 7.8, 1.497),
        (-31.02, 0.1, None),
        (45.221, 2.0, 1.84666),
        (22.175, 2.02, None),  # 25
        (25.242, 6.89, 1.62041),
        (-145.689, 18.43, None),
        (0.0, 46.2, 1.51633),
        (0.0, d29, None),  # 29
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
