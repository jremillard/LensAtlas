"""Zoom lens, 15 elements, 28.988 to 174.05 mm, f/4.51 to 7.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d30
    1: (0.849, 18.757, 6.928, 37.173655),
    2: (21.519, 7.597, 1.844, 66.781522),
    3: (37.861, 0.993, 0.727, 80.290189),
}


def rows(d5, d13, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (92.043, 2.8, 1.84666),  # 1
        (57.525, 8.7, 1.48749),
        (-278.427, 0.2, None),
        (47.1, 4.85, 1.48749),
        (165.603, d5, None),  # 5
        (82.786, 1.65, 1.7725),
        (15.333, 5.1, None),
        (-46.341, 1.3, 1.7725),
        (30.62, 0.2, None),
        (25.147, 3.75, 1.84666),  # 10
        (-70.534, 1.25, None),
        (-24.075, 1.3, 1.7725),
        (-113.233, d13, None),
        (0.0, 0.65, None),
        (30.726, 2.8, 1.497),  # 15
        (-46.24, 0.2, None),
        (64.384, 2.1, 1.48749),
        (-91.938, 2.571, None),
        (-27.279, 1.25, 1.84666),
        (-53.038, d20, None),  # 20
        (37.923, 3.5, 1.48749),
        (370.001, 8.316, None),
        (545.893, 1.65, 1.734),
        (43.816, 1.349, None),
        (123.168, 3.8, 1.51633),  # 25
        (-42.648, 0.15, None),
        (60.117, 4.3, 1.53172),
        (-39.155, 2.28, None),
        (-20.524, 1.5, 1.8044),
        (-49.11, d30, None),  # 30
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
