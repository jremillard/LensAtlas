"""Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15, d21
    1: (2.75, 15.07, 3.58, 38.016358),
    2: (15.2, 6.59, 2.91, 51.151488),
    3: (33.56, 1.16, 2.26, 64.101742),
}


def rows(d4, d10, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (70.147, 1.8, 1.84666),  # 1
        (44.666, 0.69, None),
        (49.839, 6.55, 1.7725),
        (1771.161, d4, None),
        (56.372, 1.5, 1.60311),  # 5
        (13.8, 6.51, None),
        (-44.467, 1.3, 1.804),
        (28.278, 0.35, None),
        (23.25, 3.06, 1.80518),
        (308.542, d10, None),  # 10
        (0.0, 1.0, None),
        (15.11, 4.33, 1.6516),
        (-420.553, 1.5, None),
        (-15.707, 1.5, 1.84666),
        (-48.362, d15, None),  # 15
        (-92.276, 4.0, 1.62045),
        (-15.7, 0.55, None),
        (43.34, 4.91, 1.48749),
        (-39.792, 2.78, None),
        (-11.851, 1.6, 1.834),  # 20
        (-24.083, d21, None),  # 21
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
