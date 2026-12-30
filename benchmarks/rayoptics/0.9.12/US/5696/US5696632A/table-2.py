"""Zoom lens, 13 elements, 38.8046 to 146.9311 mm, f/4.1 to 9.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1349, 4.3337, 2.5733, 13.6224, 9.4187),
    2: (14.5062, 3.2564, 3.5606, 7.0617, 25.4782),
    3: (19.979, 2.3833, 4.5237, 3.737, 41.0549),
    4: (24.5778, 1.2553, 5.6517, 1.0735, 62.0188),
}


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (63.1212, 4.27, 1.5186),  # 1
        (-46.8523, 1.26, 1.86074),
        (-76.4097, d3, None),
        (-37.029, 1.13, 1.79668),
        (24.7002, 0.88, None),  # 5
        (19.33, 2.89, 1.78472),
        (-122.816, 0.93, None),
        (-22.3702, 1.13, 1.79668),
        (5400.0365, d9, None),
        (-1110.1994, 1.88, 1.5186),  # 10
        (-21.4093, d11, None),
        (0.0, 2.51, None),
        (35.9674, 1.88, 1.51823),
        (125.5814, 0.13, None),
        (29.3767, 3.77, 1.5186),  # 15
        (-13.8166, 1.26, 1.80518),
        (-24.3599, 0.38, None),
        (-34.7066, 1.88, 1.80518),
        (-51.3329, d19, None),
        (-55.9076, 3.27, 1.80518),  # 20
        (-17.5684, 0.17, None),
        (-26.1538, 1.26, 1.84042),
        (-83.4784, 4.23, None),
        (-12.376, 1.51, 1.77279),
        (-81.5024, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
