"""Zoom lens, 15 elements, 70 to 243 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d26
    1: (1.29, 29.09, 2.76, 41.126987),
    2: (28.99, 16.82, 1.17, 54.986881),
    3: (49.98, 0.95, 6.55, 65.465676),
}


def rows(d5, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (183.309, 1.7, 1.7495),  # 1
        (69.405, 8.5, 1.48749),
        (-615.405, 0.2, None),
        (84.493, 8.0, 1.48749),
        (-360.944, d5, None),  # 5
        (-224.07, 2.3, 1.69895),
        (-93.744, 0.9, 1.79668),
        (45.515, 5.7, None),
        (-35.788, 0.9, 1.58913),
        (68.881, 4.0, 1.90837),  # 10
        (-266.591, d11, None),
        (154.897, 3.8, 1.53172),
        (-105.139, 0.2, None),
        (86.939, 6.8, 1.4645),
        (-45.776, 1.5, 1.79504),  # 15
        (-163.579, d16, None),
        (55.261, 5.0, 1.6172),
        (-244.826, 3.9, None),
        (-374.065, 3.2, 1.4645),
        (-71.491, 1.4, None),  # 20
        (-72.063, 1.6, 1.80518),
        (-250.476, 46.2, None),
        (-22.757, 2.3, 1.713),
        (-41.275, 0.1, None),
        (155.361, 2.8, 1.64831),  # 25
        (-200.597, d26, None),  # 26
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
