"""Zoom lens, 15 elements, 36 to 131 mm, f/4.4 to 5.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d26, d28
    1: (0.991, 23.422, 9.942, 4.003, 34.06),
    2: (13.473, 13.007, 7.537, 7.002, 43.012),
    3: (24.919, 2.693, 8.771, 5.177, 50.412),
}


def rows(d5, d14, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (175.652, 1.6, 1.80518),  # 1
        (58.706, 6.2, 1.58913),
        (-230.877, 0.2, None),
        (43.587, 4.1, 1.64),
        (205.503, d5, None),  # 5
        (146.648, 1.2, 1.7725),
        (16.627, 5.6, None),
        (-50.249, 1.3, 1.7725),
        (51523.284, 0.2, None),
        (25.518, 4.2, 1.5927),  # 10
        (-59.831, 0.8, None),
        (-35.289, 1.1, 1.741),
        (23.123, 2.7, 1.74077),
        (128.648, d14, None),
        (51.101, 1.9, 1.6968),  # 15
        (-256.038, 0.2, None),
        (23.855, 3.3, 1.713),
        (272.492, 1.2, None),
        (-57.766, 4.0, 1.7552),
        (35.961, 0.8, None),  # 20
        (56.773, 4.3, 1.48749),
        (-47.187, d22, None),
        (68.663, 5.1, 1.56732),
        (-26.639, 3.5, None),
        (-18.36, 1.2, 1.834),  # 25
        (-45.207, d26, None),
        (-16.38, 1.6, 1.8503),
        (-19.942, d28, None),  # 28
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
