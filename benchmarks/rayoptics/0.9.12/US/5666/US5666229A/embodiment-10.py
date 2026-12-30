"""Zoom lens, 10 elements, 38.805 to 110.512 mm, f/4.3 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.1349, 3.8931, 2.7628, 15.6901, 9.768808),
    2: (16.3181, 1.3814, 5.2744, 1.5069, 52.3196),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (42.6786, 3.893, 1.5186),  # 1
        (-42.1558, 1.507, 1.86074),
        (-73.5641, d3, None),
        (-22.9014, 1.256, 1.79668),
        (16.3256, 0.879, None),  # 5
        (17.068, 2.134, 1.80518),
        (99.5856, d7, None),
        (-3716.4597, 1.884, 1.717),
        (-30.9835, d9, None),
        (0.0, 1.884, None),  # 10
        (45.5012, 3.518, 1.5186),
        (-10.4209, 1.507, 1.80518),
        (-18.0293, d13, None),
        (-73.3316, 3.14, 1.80518),
        (-26.0305, 2.13, None),  # 15
        (-34.1206, 1.381, 1.84042),
        (-76.7867, 3.316, None),
        (-17.1995, 1.507, 1.77279),
        (-4504.6071, d19, None),  # 19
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
