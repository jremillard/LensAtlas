"""Zoom lens, 10 elements, 39 to 107 mm, f/4.3 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d12, d18
    1: (1.9807, 5.0757, 15.3649, 7.856198),
    2: (12.7342, 3.0925, 6.5946, 27.059589),
    3: (19.5764, 1.3348, 1.5101, 47.846178),
}


def rows(d3, d6, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (26.3434, 1.3, 1.80518),  # 1
        (18.7572, 3.0, 1.62041),
        (77.7584, d3, None),
        (-22.2793, 1.0, 1.77279),
        (25.0987, 2.5, 1.7552),  # 5
        (-87.6627, d6, None),
        (0.0, 1.0, None),
        (-71.9016, 2.0, 1.62041),
        (-28.6378, 0.1, None),
        (36.3811, 3.0, 1.5186),  # 10
        (-11.785, 1.0, 1.78472),
        (-20.2043, d12, None),
        (-47.1951, 2.6, 1.78472),
        (-20.9986, 1.0, None),
        (-30.3294, 1.3, 1.7481),  # 15
        (-326.1027, 4.6, None),
        (-15.0, 1.2, 1.713),
        (-66.0303, d18, None),  # 18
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
