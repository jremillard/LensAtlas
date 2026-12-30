"""Zoom lens, 16 elements, 10.71 to 101.85 mm, f/1.6 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.54  # no value depends on it

POSITIONS = {  # d5, d10, d13, d27
    1: (1.00224, 44.86062, 4.8377, 20.899936),
    2: (28.21081, 12.83591, 9.65383, 20.899946),
    3: (42.47571, 3.38776, 4.83709, 20.899934),
}


def rows(d5, d10, d13, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (114.03554, 1.4, 1.80518),  # 1
        (54.14096, 11.0, 1.60311),
        (-279.33036, 0.1, None),
        (50.6485, 6.9, 1.60311),
        (168.39185, d5, None),  # 5
        (111.32572, 1.0, 1.713),
        (15.65706, 6.3, None),
        (-20.70523, 1.0, 1.60311),
        (18.05059, 4.6, 1.72825),
        (3166.4458, d10, None),  # 10
        (-28.21079, 1.0, 1.713),
        (40.95354, 3.0, 1.7552),
        (-364.36194, d13, None),
        (-131.84266, 3.8, 1.6779),
        (-30.60149, 0.1, None),  # 15
        (89.01062, 8.6, 1.56384),
        (-21.83033, 1.0, 1.7552),
        (-89.13951, 0.1, None),
        (37.5094, 5.0, 1.6779),
        (-545.69064, 22.29852, None),  # 20
        (961.83658, 1.0, 1.75692),
        (27.18038, 4.99746, None),
        (42.60442, 3.6, 1.51454),
        (-55.5248, 0.1, None),
        (31.98664, 6.2, 1.50137),  # 25
        (-21.49719, 1.0, 1.79668),
        (-53.01002, d27, None),  # 27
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
