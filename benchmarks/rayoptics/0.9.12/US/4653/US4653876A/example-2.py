"""Macro lens, 9 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17
    1: (1e10, 2.03, 37.544892),
    2: (147.520627, 66.12, 37.527746),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (86.526, 4.07, 1.7859),  # 1
        (-4267.522, 0.1, None),
        (36.83, 7.65, 1.788),
        (66.795, 2.33, None),
        (141.154, 4.06, 1.76182),  # 5
        (30.113, 16.01, None),
        (-30.32, 2.24, 1.7618),
        (-70.372, 8.64, 1.81554),
        (-40.206, 0.1, None),
        (171.267, 5.09, 1.7725),  # 10
        (-92.122, d11, None),
        (-115.406, 6.13, 1.80518),
        (-64.414, 14.08, None),
        (-43.997, 2.45, 1.85026),
        (114.325, 1.55, None),  # 15
        (85.374, 7.63, 1.64769),
        (-103.353, d17, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
