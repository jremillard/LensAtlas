"""Zoom lens, 15 elements, 36.01 to 102 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d24, d28
    1: (1.2, 20.543, 7.463, 40.18455),
    2: (6.273, 12.543, 12.488, 40.59302),
    3: (14.709, 4.548, 14.262, 46.08559),
    4: (17.895, 2.5, 9.0, 56.17545),
}


def rows(d6, d13, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (46.826, 1.9, 1.80518),  # 1
        (30.35, 0.109, None),
        (30.661, 6.655, 1.60311),
        (70.885, 0.1, None),
        (36.988, 5.3, 1.60311),  # 5
        (279.853, d6, None),
        (125.955, 1.2, 1.83481),
        (17.82, 4.0, None),
        (-52.065, 1.5, 1.80518),
        (-40.385, 1.0, 1.6968),  # 10
        (24.387, 4.347, None),
        (33.936, 2.498, 1.80518),
        (356.199, d13, None),
        (37.084, 2.7, 1.83481),
        (-117.372, 0.1, None),  # 15
        (21.577, 2.5, 1.7725),
        (50.256, 0.733, None),
        (289.39, 1.1, 1.80518),
        (34.461, 5.345, None),
        (287.5, 1.0, 1.834),  # 20
        (14.319, 4.3, 1.48749),
        (-35.909, 0.1, None),
        (83.696, 2.0, 1.60342),
        (-104.41, d24, None),
        (-43.168, 1.35, 1.834),  # 25
        (40.373, 0.973, None),
        (42.446, 4.809, 1.56732),
        (-32.66, d28, None),  # 28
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
