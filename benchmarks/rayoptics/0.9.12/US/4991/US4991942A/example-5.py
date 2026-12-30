"""Zoom lens, 10 elements, 8.24 to 23.47 mm, f/2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d11, d19, d21
    1: (2.27, 9.35, 5.44, 1.03, 3.456321),
    2: (7.84, 3.78, 3.28, 3.19, 3.456071),
    3: (10.62, 0.99, 1.01, 5.46, 3.461385),
}


def rows(d5, d10, d11, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (92.584, 1.2, 1.834),  # 1
        (19.564, 6.0, 1.51633),
        (-71.69, 0.15, None),
        (38.124, 2.8, 1.7725),
        (-100.187, d5, None),  # 5
        (97.637, 1.0, 1.7725),
        (14.118, 2.0, None),
        (-11.793, 0.8, 1.834),
        (7.468, 2.5, 1.84666),
        (-57.161, d10, None),  # 10
        (0.0, d11, None),
        (35.066, 2.0, 1.7725),
        (-25.503, 0.15, None),
        (7.235, 3.0, 1.60311),
        (-57.755, 0.5, None),  # 15
        (-24.601, 3.5, 1.84666),
        (5.936, 2.24, None),
        (13.783, 2.0, 1.834),
        (-20.396, d19, None),
        (0.0, 6.45, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
