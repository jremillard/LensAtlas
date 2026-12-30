"""Zoom lens, 24 elements, 307.5 to 585 mm, f/5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d25
    1: (18.39, 47.25, 17.06),
    2: (37.89, 1.0, 43.81),
}


def rows(d8, d18, d25):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (145.014, 11.48, 1.48749),  # 1
        (-1333.836, 0.3, None),
        (180.986, 3.55, 1.90366),
        (97.49, 1.07, None),
        (105.938, 9.71, 1.43387),  # 5
        (450.929, 0.6, None),
        (118.185, 9.1, 1.497),
        (750.636, d8, None),
        (174.712, 7.53, 1.90366),
        (-204.573, 2.3, 1.6968),  # 10
        (99.246, 2.65, None),
        (249.936, 2.1, 1.6968),
        (50.981, 7.19, 1.90366),
        (240.231, 1.46, None),
        (5349.687, 2.0, 1.83481),  # 15
        (66.245, 9.53, None),
        (-72.103, 1.95, 1.83481),
        (-321.471, d18, None),
        (560.513, 4.95, 1.497),
        (-166.896, 0.15, None),  # 20
        (142.101, 5.23, 1.497),
        (-627.922, 0.15, None),
        (120.487, 2.2, 1.90366),
        (67.178, 6.47, 1.497),
        (-4634.016, d25, None),  # 25
        (-180.13, 2.0, 1.76182),
        (-226.825, 0.2, None),
        (58.729, 4.35, 1.51633),
        (85.121, 55.1, None),
        (0.0, 19.72, None),  # 30
        (127.332, 3.73, 1.8061),
        (-127.332, 1.55, 1.51633),
        (63.359, 1.43, None),
        (-192.972, 1.5, 1.755),
        (65.062, 5.54, None),  # 35
        (63.797, 3.47, 1.57099),
        (-69.738, 0.15, None),
        (71.251, 3.86, 1.51633),
        (286.976, 1.57, None),
        (-62.222, 1.6, 1.91082),  # 40
        (247.077, 41.72, None),
        (86.326, 5.44, 1.6398),
        (-128.802, 2.0, 1.91082),
        (2392.47, 75.7, None),  # 44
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
print(json.dumps(out))
