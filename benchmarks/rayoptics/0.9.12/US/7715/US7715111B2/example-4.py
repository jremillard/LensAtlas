"""Zoom projection lens, 15 elements, focal length 1 to 1.315. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d17, d19, d26, d30
    1: (0.625, 0.01, 0.655, 0.01, 0.01, 0.0005949534),
    2: (0.268, 0.194, 0.019, 0.569, 0.258, 0.001121083),
}


def rows(d8, d13, d17, d19, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (2.74, 0.268, 1.6516),  # 1
        (16.367, 0.019, None),
        (1.935, 0.106, 1.4875),
        (0.994, 0.326, None),
        (114.588, 0.058, 1.497),  # 5
        (1.085, 0.367, None),
        (-1.357, 0.086, 1.4875),
        (-6.598, d8, None),
        (-14.637, 0.086, 1.8061),
        (1.226, 0.343, 1.6968),  # 10
        (-2.277, 0.004, None),
        (1.825, 0.185, 1.7725),
        (-14.505, d13, None),
        (1.128, 0.289, 1.5481),
        (-1.484, 0.044, 1.5174),  # 15
        (0.848, 0.211, None),
        (0.0, d17, None),
        (5.429, 0.071, 1.4875),
        (-3.599, d19, None),
        (2.409, 0.048, 1.5182),  # 20
        (1.084, 0.193, None),
        (-0.662, 0.067, 1.7174),
        (2.055, 0.228, 1.497),
        (-0.998, 0.004, None),
        (6.503, 0.226, 1.618),  # 25
        (-1.286, d26, None),
        (2.144, 0.2, 1.8061),
        (-7.217, 0.432, None),
        (0.0, 0.907, 1.5163),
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
