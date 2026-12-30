"""Zoom lens, 10 elements, 38.815 to 110.516 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d13, d19
    1: (2.1349, 5.0233, 12.5581, 11.75616),
    2: (9.6698, 3.1395, 6.907, 26.29427),
    3: (17.2047, 1.2558, 1.2558, 53.64148),
}


def rows(d3, d7, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (30.1982, 3.893, 1.5186),  # 1
        (-113.3634, 1.381, 1.86074),
        (7506.208, d3, None),
        (-23.7196, 1.256, 1.7481),
        (21.8789, 1.005, None),  # 5
        (22.7657, 1.758, 1.86074),
        (76.8698, d7, None),
        (0.0, 1.884, None),
        (44.3102, 1.884, 1.5186),
        (-31.3119, 0.126, None),  # 10
        (46.5835, 3.014, 1.5168),
        (-11.7664, 1.256, 1.80518),
        (-21.7079, d13, None),
        (-48.5717, 2.888, 1.80518),
        (-21.3746, 0.628, None),  # 15
        (-61.7549, 1.381, 1.84042),
        (-760.9659, 4.395, None),
        (-13.1379, 1.507, 1.77279),
        (-88.9699, d19, None),  # 19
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
