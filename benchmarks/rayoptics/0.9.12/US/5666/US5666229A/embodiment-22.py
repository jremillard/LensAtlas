"""Zoom lens, 12 elements, 38.8 to 121.818 mm, f/4.2 to 9.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d13, d17, d23
    1: (2.1349, 3.5163, 4.0186, 14.2797, 9.471214),
    2: (12.3788, 2.1298, 5.4051, 6.1305, 31.17084),
    3: (17.2777, 1.0047, 6.5302, 1.8837, 56.43229),
}


def rows(d5, d11, d13, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-100.5729, 1.5, 1.80384),  # 1
        (42.6868, 3.51, 1.56384),
        (-71.3582, 0.13, None),
        (39.2139, 3.01, 1.6228),
        (-183.95, d5, None),  # 5
        (-31.2574, 1.26, 1.80411),
        (26.1122, 1.0, None),
        (18.5106, 2.76, 1.78472),
        (-85.1359, 1.0, None),
        (-21.4109, 1.26, 1.76684),  # 10
        (301.5949, d11, None),
        (-2139.4562, 1.88, 1.5186),
        (-17.717, d13, None),
        (23.2348, 3.27, 1.53996),
        (-12.1777, 1.26, 1.80518),  # 15
        (-32.5065, 0.63, None),
        (0.0, d17, None),
        (-64.1787, 2.89, 1.80518),
        (-18.9047, 0.68, None),
        (-25.1436, 1.26, 1.84042),  # 20
        (-120.8813, 4.1, None),
        (-12.9063, 1.51, 1.77279),
        (-53.5807, d23, None),  # 23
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
