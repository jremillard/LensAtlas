"""Zoom lens, 18 elements, 200 to 599.998 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d16, d21, d24, d31
    1: (4.685, 75.626, 9.082, 113.559667),
    2: (39.573, 37.776, 12.045, 113.554391),
    3: (50.919, 1.236, 37.238, 113.552255),
}


def rows(d16, d21, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (308.948, 12.0, 1.49782),  # 1
        (-789.723, 0.5, None),
        (138.132, 5.6, 1.75692),
        (94.277, 20.0, 1.49782),
        (538.815, 68.438, None),  # 5
        (-2329.747, 3.5, 1.713),
        (163.185, 5.0, None),
        (-400.119, 3.5, 1.74443),
        (142.864, 1.5, None),
        (147.991, 6.7, 1.68893),  # 10
        (-903.769, 26.857, None),
        (234.078, 5.5, 1.62041),
        (-708.172, 0.2, None),
        (186.225, 3.6, 1.7552),
        (125.5, 7.2, 1.49782),  # 15
        (-452.333, d16, None),
        (7497.915, 2.1, 1.6516),
        (70.701, 5.0, None),
        (-75.634, 2.3, 1.713),
        (65.0, 4.0, 1.86074),  # 20
        (332.191, d21, None),
        (182.524, 7.2, 1.61272),
        (-50.2, 2.4, 1.75692),
        (-130.192, d24, None),
        (67.354, 4.6, 1.49782),  # 25
        (130.346, 52.4, None),
        (120.0, 4.7, 1.54739),
        (-132.3, 14.8, None),
        (-59.6, 1.8, 1.79668),
        (100.0, 5.5, 1.51454),  # 30
        (-79.756, d31, None),  # 31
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
