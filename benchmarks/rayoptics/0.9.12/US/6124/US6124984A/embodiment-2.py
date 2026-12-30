"""Zoom lens, 8 elements, 6.15 to 17.5 mm, f/3.87 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (11.041, 1.902, 1.0),
    2: (3.1224, 7.3444, 1.0),
    3: (0.5, 12.45, 1.0),
}


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (76.2462, 0.8, 1.7725),  # 1
        (6.6277, 0.95, None),
        (7.1449, 1.5, 1.84666),
        (10.7265, d4, None),
        (0.0, 1.0, None),  # 5
        (4.516, 1.3, 1.6516),
        (-27.594, 0.1, None),
        (4.8289, 1.3, 1.62041),
        (20.0406, 0.45, None),
        (-7.1739, 0.8, 1.79504),  # 10
        (3.1693, 1.0, None),
        (-49.2619, 1.3, 1.60342),
        (-8.1642, d13, None),
        (20.8166, 1.5, 1.7725),
        (-12.8199, 0.5, None),  # 15
        (0.0, 3.05, 1.5168),
        (0.0, d17, None),  # 17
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
