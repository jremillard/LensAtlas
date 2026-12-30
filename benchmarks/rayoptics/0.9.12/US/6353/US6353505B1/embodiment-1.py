"""Zoom lens, 13 elements, 29.07 to 101.33 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d26
    1: (1.81, 9.37, 4.32, 37.999315),
    2: (15.13, 5.51, 3.36, 47.478151),
    3: (28.77, 1.0, 2.69, 61.754113),
}


def rows(d5, d13, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (144.829, 1.8, 1.84666),  # 1
        (60.203, 7.4, 1.60311),
        (-862.771, 0.1, None),
        (42.322, 5.3, 1.6968),
        (113.809, d5, None),  # 5
        (49.562, 1.5, 1.804),
        (11.232, 4.36, None),
        (-41.468, 1.3, 1.804),
        (29.517, 0.1, None),
        (20.276, 3.05, 1.84666),  # 10
        (-71.65, 0.81, None),
        (-23.914, 1.3, 1.7725),
        (-106.46, d13, None),
        (0.0, 1.0, None),
        (14.924, 3.9, 1.51742),  # 15
        (-43.581, 0.1, None),
        (25.921, 2.4, 1.62299),
        (-552.511, 1.59, None),
        (-15.687, 1.5, 1.84666),
        (-494.584, d20, None),  # 20
        (-66.14, 3.03, 1.66998),
        (-14.092, 0.1, None),
        (51.733, 3.0, 1.48749),
        (-27.579, 1.92, None),
        (-11.596, 1.6, 1.83481),  # 25
        (-32.357, d26, None),  # 26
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
