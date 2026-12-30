"""Zoom lens, 11 elements, 39 to 102.04 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.2, 13.82, 8.891005),
    2: (8.93, 6.56, 29.716901),
    3: (12.82, 3.07, 49.394755),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-81.208, 1.5, 1.834),  # 1
        (36.83, 0.5, None),
        (33.534, 5.52, 1.51633),
        (-38.625, 0.1, None),
        (30.331, 3.18, 1.62041),  # 5
        (250.834, d6, None),
        (-25.364, 1.2, 1.83481),
        (20.031, 3.24, 1.80518),
        (-79.76, 7.16, None),
        (69.379, 5.67, 1.51821),  # 10
        (-11.998, 1.35, 1.80518),
        (-22.095, 0.1, None),
        (145.924, 2.0, 1.58913),
        (-36.5, d14, None),
        (-101.608, 3.04, 1.80518),  # 15
        (-23.884, 1.99, None),
        (-24.348, 1.3, 1.834),
        (341.863, 3.84, None),
        (-15.639, 1.4, 1.7725),
        (-62.435, d20, None),  # 20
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
