"""Projection zoom lens, 24 to 31 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d16, d25, d30
    1: (4.79, 9.1988, 2.213, 1.31, 11.385),
    2: (2.859, 0.4289, 8.094, 6.1309, 11.309),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (68.397, 6.5, 1.8042),  # 1
        (239.747, 0.2, None),
        (42.601, 1.6, 1.7725),
        (26.6, 12.9, None),
        (270.537, 1.5, 1.60311),  # 5
        (26.764, 7.5, None),
        (-54.374, 1.4, 1.497),
        (42.343, d8, None),
        (66.067, 5.0, 1.835),
        (-186.947, d10, None),  # 10
        (50.223, 8.4, 1.64769),
        (-30.869, 1.0, 1.80518),
        (-72.041, 18.4, None),
        (60.417, 5.0, 1.4565),
        (-23.818, 1.0, 1.58913),  # 15
        (-35.656, d16, None),
        (-112.071, 2.2, 1.71736),
        (43.684, 3.5, None),
        (-16.985, 1.0, 1.7552),
        (77.377, 9.1, 1.60311),  # 20
        (-22.845, 0.2, None),
        (-2626.417, 5.5, 1.7725),
        (-57.487, 0.2, None),
        (52.434, 5.7, 1.60311),
        (168.606, d25, None),  # 25
        (48.037, 6.1, 1.78472),
        (197.165, 0.8, None),
        (0.0, 25.0, 1.58913),
        (0.0, 3.0, 1.5168),
        (0.0, d30, None),  # 30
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
print(json.dumps(out))
