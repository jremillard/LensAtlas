"""Telephoto lens, 11 elements, 105.187 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d19
    1: (1e10, 9.8444, 2.5291, 42.947301),
    2: (268.6618, 16.5398, 28.7699, 42.947647),
}


def rows(d6, d11, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (78.231, 4.15, 1.76684),  # 1
        (663.375, 0.7, None),
        (31.99, 6.7, 1.76684),
        (79.989, 4.0, 1.58267),
        (-177.053, 3.3, 1.7552),  # 5
        (23.92, d6, None),
        (-43.896, 8.0, 1.67003),
        (-58.056, 3.0, None),
        (309.188, 2.0, 1.71736),
        (63.787, 4.0, 1.7335),  # 10
        (-63.636, d11, None),
        (-111.194, 4.0, 1.66755),
        (-53.353, 2.0, None),
        (-113.983, 1.8, 1.80218),
        (45.948, 1.8, None),  # 15
        (41.777, 6.0, 1.66446),
        (-130.887, 4.6, None),
        (-40.915, 2.0, 1.79631),
        (-109.967, d19, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
