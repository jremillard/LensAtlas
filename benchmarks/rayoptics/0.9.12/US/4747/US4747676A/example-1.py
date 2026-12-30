"""Wide-angle lens, 7 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14
    1: (1e10, 29.05, 97.320799),
    2: (2030.288767, 28.85, 102.458623),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (75.694, 4.19, 1.62041),  # 1
        (40.957, 25.41, None),
        (-78.203, 4.97, 1.80518),
        (-174.219, 2.26, None),
        (-202.514, 12.95, 1.7725),  # 5
        (-84.758, 0.39, None),
        (63.494, 11.77, 1.8061),
        (282.74, d8, None),
        (-182.342, 5.23, 1.80518),
        (68.63, 2.54, None),  # 10
        (434.174, 6.4, 1.7725),
        (-62.338, 0.36, None),
        (49.062, 7.19, 1.71736),
        (55.98, d14, None),  # 14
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
radius, thickness, index = table[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (table[1][0], 0.0, None)]))
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
