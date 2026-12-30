"""Wide-angle zoom projection lens, 1.43 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d17, d21, d25
    1: (1e10, 0.093, 0.805, 1.024, 0.146, 0.158),
    2: (1e10, 0.093, 0.57, 0.804, 0.279, 0.48),
    3: (1e10, 0.093, 0.347, 0.468, 0.444, 0.874),
    4: (44.72, 0.035, 0.849, 1.024, 0.146, 0.158),
    5: (44.72, 0.035, 0.615, 0.804, 0.279, 0.48),
    6: (44.72, 0.035, 0.392, 0.468, 0.444, 0.874),
}


def rows(d8, d10, d17, d21, d25):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (3.964, 0.319, 1.713),  # 1
        (16.234, 0.008, None),
        (2.863, 0.129, 1.7725),
        (1.267, 0.328, None),
        (4.025, 0.107, 1.713),  # 5
        (1.595, 0.496, None),
        (-1.606, 0.1, 1.48749),
        (-1.772, d8, None),
        (-2.488, 0.099, 1.497),
        (4.449, d10, None),  # 10
        (-8.421, 0.084, 1.84666),
        (2.674, 0.317, 1.8042),
        (-3.278, 0.006, None),
        (4.031, 0.171, 1.80518),
        (-19.471, 0.006, None),  # 15
        (4.128, 0.251, 1.80518),
        (29.01, d17, None),
        (1.433, 0.069, 1.80518),
        (1.096, 0.088, None),
        (1.151, 0.236, 1.51823),  # 20
        (-10.896, d21, None),
        (5.735, 0.048, 1.80518),
        (1.171, 0.113, None),
        (9.898, 0.109, 1.8061),
        (-4.729, d25, None),  # 25
        (-1.168, 0.088, 1.80518),
        (3.195, 0.316, 1.48749),
        (-1.639, 0.006, None),
        (7.261, 0.305, 1.713),
        (-2.091, 0.006, None),  # 30
        (3.391, 0.22, 1.84666),
        (-16.494, 0.397, None),
        (0.0, 1.348, 1.51633),
        (0.0, 0.03267905, None),  # 34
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
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
