"""Zoom lens, 11 elements, 39.5 to 136.9 mm, f/3.8 to 10.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.02, 13.824, 8.492),
    2: (10.069, 6.775, 32.25),
    3: (13.47, 3.374, 64.928),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-36.452, 1.5, 1.84666),  # 1
        (-65.659, 0.15, None),
        (94.014, 2.4, 1.497),
        (37078.444, 0.15, None),
        (47.876, 3.9, 1.497),  # 5
        (-51.426, d6, None),
        (-25.378, 1.0, 1.7725),
        (15.454, 3.86, 1.72825),
        (-61.544, 7.89, None),
        (85.933, 4.25, 1.48749),  # 10
        (-11.816, 1.2, 1.84666),
        (-21.172, 0.15, None),
        (74.806, 2.65, 1.497),
        (-26.927, d14, None),
        (-174.349, 3.29, 1.80518),  # 15
        (-20.267, 0.15, None),
        (-28.027, 1.2, 1.7725),
        (74.906, 4.31, None),
        (-13.028, 1.5, 1.7725),
        (-84.078, d20, None),  # 20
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
