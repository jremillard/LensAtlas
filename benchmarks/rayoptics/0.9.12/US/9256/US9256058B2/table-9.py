"""Zoom lens, 24 elements, 72.1 to 291 mm, f/4.2519 to 6.3077. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d25, d31, d35, d37
    1: (27.2994, 24.1336, 5.0483, 4.4201, 11.7641, 18.66),
    2: (56.7662, 17.3427, 4.0747, 1.504, 14.6802, 26.4245),
    3: (66.8379, 1.572, 6.4009, 2.8355, 13.3487, 39.8695),
}


def rows(d6, d12, d25, d31, d35, d37):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (249.5578, 1.5, 1.834),  # 1
        (76.6801, 0.01, 1.56732),
        (76.6801, 5.404, 1.497),
        (-415.9125, 0.15, None),
        (74.9171, 5.123, 1.48749),  # 5
        (-373.1804, d6, None),
        (-113.576, 0.8, 1.74546),
        (18.299, 0.01, 1.56732),
        (18.299, 2.5665, 1.80518),
        (69.1683, 1.987, None),  # 10
        (-41.5554, 0.8, 1.8042),
        (1027.6603, d12, None),
        (34.0523, 3.303, 1.497),
        (-52.3911, 0.1, None),
        (47.0749, 2.1776, 1.48749),  # 15
        (-106.4688, 0.1, None),
        (30.899, 3.4205, 1.48749),
        (-33.1763, 0.01, 1.56732),
        (-33.1763, 0.8, 1.90888),
        (66.1108, 6.8, None),  # 20
        (-503.4365, 0.7, 1.77554),
        (15.8629, 0.01, 1.56732),
        (15.8629, 2.1182, 1.90366),
        (40.2035, 2.4723, None),
        (0.0, d25, None),  # 25
        (54.7228, 2.3101, 1.60241),
        (-29.1238, 0.1, None),
        (21.8055, 2.9393, 1.52364),
        (-24.6681, 0.01, 1.56732),
        (-24.6681, 0.675, 1.90366),  # 30
        (80.8965, d31, None),
        (49.9105, 1.5, 1.80518),
        (-60.6167, 0.01, 1.56732),
        (-60.6167, 0.588, 1.76157),
        (16.7139, d35, None),  # 35
        (-25.3286, 0.94, 1.48749),
        (-95.586, d37, None),
        (0.0, 2.8, 1.5168),
        (0.0, 1.0, None),  # 39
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
