"""Zoom lens, 22 elements, 8 to 136 mm, f/1.9 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.4  # no value depends on it

POSITIONS = {  # d12, d19, d22, d30
    1: (0.79, 45.29, 6.52, 40.45),
    2: (32.79, 9.67, 10.61, 39.97),
    3: (47.0, 11.82, 1.85, 32.37),
}


def rows(d12, d19, d22, d30):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (-162.40263, 2.2, 1.78),  # 1
        (84.92244, 1.17956, None),
        (88.24163, 7.41675, 1.43387),
        (335.76141, 0.2, None),
        (162.31038, 12.74039, 1.43387),  # 5
        (-95.73216, 7.63816, None),
        (153.60089, 5.74687, 1.43387),
        (-587.53678, 0.15, None),
        (99.60615, 7.75841, 1.43387),
        (-305.19834, 0.15, None),  # 10
        (55.32476, 4.77294, 1.76385),
        (108.02287, d12, None),
        (68.96484, 0.9, 1.882997),
        (13.39106, 4.69706, None),
        (-66.60538, 6.78047, 1.808095),  # 15
        (-11.97242, 0.7, 1.882997),
        (47.56807, 0.2, None),
        (25.39273, 2.78394, 1.78),
        (80.56031, d19, None),
        (-27.49269, 0.7, 1.75),  # 20
        (24.62014, 3.06303, 1.84649),
        (168.63733, d22, None),
        (0.0, 2.28825, None),
        (-74.6702, 3.06933, 1.638539),
        (-30.4487, 0.15, None),  # 25
        (358.69949, 2.26245, 1.518229),
        (-152.97822, 0.08283, None),
        (45.03467, 6.84723, 1.517417),
        (-31.73498, 0.9, 1.75),
        (-113.4865, d30, None),  # 30
        (216.26991, 2.92004, 1.496999),
        (-88.02005, 3.39672, None),
        (74.51748, 1.4, 1.78),
        (20.98634, 5.97147, 1.48749),
        (114.08808, -0.01752, None),  # 35
        (45.4639, 8.65126, 1.50127),
        (-20.93765, 1.4, 1.834807),
        (-228.69944, 0.14662, None),
        (117.08763, 6.17237, 1.50127),
        (-28.40603, 4.0, None),  # 40
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 7.34, None),  # 43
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
