"""Zoom lens, 15 elements, 58.01 to 238 mm, f/4.16 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d21, d25, d27
    1: (5.87, 24.92, 19.96, 4.1, 11.86, 40.032533),
    2: (43.27, 11.49, 21.96, 8.13, 7.83, 51.446231),
    3: (60.87, 1.49, 26.58, 8.16, 7.8, 56.83087),
}


def rows(d5, d10, d16, d21, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (75.574, 4.71, 1.48749),  # 1
        (-553.304, 0.15, None),
        (93.333, 1.7, 1.65412),
        (36.686, 6.86, 1.48749),
        (209.042, d5, None),  # 5
        (-304.867, 0.8, 1.713),
        (18.724, 2.72, 1.80809),
        (45.113, 2.1, None),
        (-35.845, 0.8, 1.77077),
        (410.714, d10, None),  # 10
        (59.413, 3.45, 1.76385),
        (-61.689, 0.3, None),
        (35.134, 4.12, 1.497),
        (-51.421, 1.12, 1.90366),
        (213.538, 4.48, None),  # 15
        (0.0, d16, None),
        (-131.955, 1.0, 1.8),
        (18.294, 4.0, 1.51742),
        (-69.004, 1.0, None),
        (28.751, 2.86, 1.834),  # 20
        (107.786, d21, None),
        (-31.013, 2.18, 1.90366),
        (-23.84, 1.7, None),
        (-25.459, 0.7, 1.48749),
        (35.53, d25, None),  # 25
        (66.834, 2.38, 1.83602),
        (-288.201, d27, None),  # 27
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
