"""Telephoto lens, 10 elements, 1000 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1930.696, 93.727, 1.48605),  # 1
    (-1985.752, 157.321, None),
    (2169.018, 87.478, 1.48605),
    (-945.731, 3.537, None),
    (-917.788, 24.994, 1.697),  # 5
    (3781.912, 44.989, None),
    (-1209.273, 24.994, 1.697),
    (173343.0, 1.499, None),
    (914.125, 87.478, 1.48605),
    (-2319.675, 778.803, None),  # 10
    (0.0, 78.869, None),
    (396.283, 42.763, 1.48605),
    (-523.51, 9.781, None),
    (-444.264, 19.995, 1.697),
    (-4227.905, 30.275, None),  # 15
    (-3374.885, 19.995, 1.697),
    (812.577, 9.668, None),
    (334.555, 42.764, 1.48605),
    (-699.814, 225.937, None),
    (-249.564, 12.544, 1.697),  # 20
    (2177.73, 44.148, None),  # 21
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
