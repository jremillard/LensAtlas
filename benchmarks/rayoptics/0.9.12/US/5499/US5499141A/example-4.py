"""Zoom lens, 11 elements, 39 to 111.1 mm, f/3.7 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d9, d15, d21
    1: (2.5219, 1.8931, 6.695, 13.1072, 9.652973),
    2: (8.6014, 3.8862, 4.7019, 7.0277, 25.410716),
    3: (13.736, 6.4678, 2.1203, 1.8931, 54.654492),
}


def rows(d4, d6, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (60.5278, 1.641, 1.80518),  # 1
        (34.7806, 0.631, None),
        (30.7151, 3.147, 1.6228),
        (-228.7947, d4, None),
        (-29.4103, 1.262, 1.67025),  # 5
        (-64.0262, d6, None),
        (-36.7238, 1.262, 1.77279),
        (29.1277, 2.406, 1.7552),
        (-105.3165, d9, None),
        (0.0, 1.893, None),  # 10
        (66.1851, 2.064, 1.62041),
        (-51.0312, 0.126, None),
        (55.6168, 3.433, 1.5186),
        (-12.1334, 2.639, 1.80518),
        (-21.3151, d15, None),  # 15
        (-38.1622, 2.671, 1.7552),
        (-19.778, 1.79, None),
        (-26.2643, 1.515, 1.7481),
        (-66.0439, 3.752, None),
        (-15.2834, 1.515, 1.713),  # 20
        (-231.6359, d21, None),  # 21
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
