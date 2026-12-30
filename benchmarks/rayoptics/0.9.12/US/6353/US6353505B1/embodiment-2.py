"""Zoom lens, 13 elements, 29.08 to 101.33 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d26
    1: (1.79, 9.17, 4.63, 38.0),
    2: (15.21, 5.37, 3.61, 47.66),
    3: (29.04, 1.01, 2.81, 62.17),
}


def rows(d5, d13, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (141.79, 1.8, 1.84666),  # 1
        (60.067, 7.4, 1.60311),
        (-773.915, 0.1, None),
        (43.203, 5.3, 1.6968),
        (113.073, d5, None),  # 5
        (52.375, 1.5, 1.804),
        (11.265, 4.31, None),
        (-46.907, 1.3, 1.804),
        (29.56, 0.1, None),
        (19.709, 3.05, 1.84666),  # 10
        (-74.14, 0.8, None),
        (-24.654, 1.3, 1.7725),
        (-198.674, d13, None),
        (0.0, 1.0, None),
        (17.579, 3.6, 1.6968),  # 15
        (-87.318, 0.1, None),
        (30.862, 2.6, 1.54814),
        (-67.45, 1.45, None),
        (-16.506, 1.5, 1.84666),
        (409.28, d20, None),  # 20
        (-89.472, 3.03, 1.58144),
        (-13.59, 0.1, None),
        (50.451, 3.0, 1.48749),
        (-26.456, 1.81, None),
        (-11.902, 1.6, 1.83481),  # 25
        (-32.6, d26, None),  # 26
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
