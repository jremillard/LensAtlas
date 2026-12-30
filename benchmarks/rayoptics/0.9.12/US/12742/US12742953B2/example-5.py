"""Zoom lens, 19 elements, 199.98 to 980.38 mm, f/6.43 to 9.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d14, d23, d26, d30, d33
    1: (67.97, 2.0, 55.86, 40.86, 23.33, 33.37, 38.646522),
    2: (160.43, 6.44, 55.47, 41.03, 11.25, 38.91, 40.97235),
    3: (187.98, 8.67, 0.98, 45.75, 2.0, 36.52, 100.18689),
}


def rows(d5, d10, d14, d23, d26, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (268.457, 11.38, 1.48749),  # 1
        (-497.277, 12.61, None),
        (152.103, 14.8, 1.43875),
        (-445.928, 2.7, 1.6134),
        (245.757, d5, None),  # 5
        (-2147.592, 3.9, 1.76182),
        (-68.466, 1.4, 1.7725),
        (140.459, 1.64, None),
        (-313.103, 1.4, 1.83481),
        (360.786, d10, None),  # 10
        (-264.245, 1.4, 1.90525),
        (470.676, 0.38, None),
        (298.312, 1.93, 1.8081),
        (-3695.446, d14, None),
        (44.959, 9.19, 1.497),  # 15
        (-99.933, 0.55, None),
        (157.984, 1.35, 1.7725),
        (27.027, 6.73, 1.54072),
        (354.035, 0.45, None),
        (80.294, 7.02, 1.51823),  # 20
        (-34.972, 1.3, 1.7725),
        (422.356, 5.21, None),
        (0.0, d23, None),
        (66.49, 1.3, 2.00069),
        (35.232, 4.55, 1.6134),  # 25
        (-79.073, d26, None),
        (716.73, 2.1, 1.51742),
        (-85.93, 1.09, None),
        (-125.479, 0.9, 1.59522),
        (33.062, d30, None),  # 30
        (-43.468, 1.3, 1.497),
        (56.19, 4.16, 1.72047),
        (-191.732, d33, None),  # 33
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
