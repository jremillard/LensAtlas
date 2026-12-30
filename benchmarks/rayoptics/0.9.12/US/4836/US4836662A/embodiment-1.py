"""Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (1.514, 26.713, 50.650971),
    2: (21.057, 14.167, 63.20383),
    3: (37.86, 1.2, 76.17999),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (89.49, 2.3, 1.7552),  # 1
        (44.643, 9.0, 1.62012),
        (-309.685, d3, None),
        (-970.005, 5.01, 1.7552),
        (-37.775, 1.5, 1.6516),  # 5
        (51.873, 5.1, None),
        (-38.194, 1.3, 1.6968),
        (-206.631, d8, None),
        (176.622, 7.05, 1.67003),
        (-27.963, 1.5, 1.7847),  # 10
        (-78.566, 0.65, None),
        (31.596, 6.5, 1.51454),
        (-329.451, 2.01, None),
        (-151.835, 2.0, 1.80518),
        (421.122, 26.41, None),  # 15
        (90.256, 2.91, 1.7495),
        (-116.777, 6.78, None),
        (-26.214, 1.2, 1.7725),
        (-73.163, d19, None),  # 19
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
