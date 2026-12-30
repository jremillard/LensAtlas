"""Zoom lens, 12 elements, 72.818 to 205.565 mm, f/4.5 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (0.939, 20.091, 42.052),
    2: (25.106, 10.046, 49.813),
    3: (32.939, 1.65, 64.511),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (107.2, 3.85, 1.5168),  # 1
        (-1450.001, 0.2, None),
        (79.42, 1.95, 1.80518),
        (47.81, 6.3, 1.5168),
        (-1449.991, d5, None),  # 5
        (-203.083, 1.0, 1.6968),
        (20.547, 3.86, 1.86074),
        (37.163, 3.2, None),
        (-38.171, 1.0, 1.6968),
        (-497.113, d10, None),  # 10
        (85.72, 4.55, 1.61272),
        (-31.16, 1.0, 1.71736),
        (-54.35, 0.2, None),
        (27.615, 5.16, 1.48749),
        (-88.0, 2.94, None),  # 15
        (-55.0, 2.0, 1.7552),
        (0.0, 36.1, None),
        (-17.3, 1.27, 1.6968),
        (-30.5, 0.2, None),
        (700.0, 2.48, 1.71736),  # 20
        (-68.001, d21, None),  # 21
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
