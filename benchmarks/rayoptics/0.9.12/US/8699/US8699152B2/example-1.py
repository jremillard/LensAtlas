"""Projection zoom lens, 17 elements, 1 to 1.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.05  # no value depends on it

POSITIONS = {  # d13, d16, d18, d21, d30, d34
    1: (0.8, 2.204, 0.128, 1.06, 0.021, 2.53384e-05),
    2: (0.206, 1.3, 1.439, 0.311, 0.954, 0.0009434138),
    3: (0.11, 0.03, 1.794, 0.343, 1.934, 0.0002022517),
}


def rows(d13, d16, d18, d21, d30, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (3.736, 0.132, 1.8052),  # 1
        (2.289, 0.322, None),
        (3.471, 0.449, 1.7725),
        (21.328, 0.013, None),
        (3.207, 0.098, 1.7725),  # 5
        (1.6, 0.357, None),
        (5.846, 0.085, 1.7725),
        (2.112, 0.306, None),
        (-14.471, 0.073, 1.6968),
        (3.793, 0.269, None),  # 10
        (-3.772, 0.077, 1.618),
        (11.312, 0.496, 1.738),
        (-7.879, d13, None),
        (4.732, 0.086, 1.7283),
        (1.556, 0.683, 1.738),  # 15
        (-5.998, d16, None),
        (3.484, 0.226, 1.6968),
        (-25.065, d18, None),
        (-3.673, 0.054, 1.4875),
        (-23.5, 0.043, None),  # 20
        (0.0, d21, None),
        (-19.34, 0.055, 1.6727),
        (2.049, 0.031, None),
        (3.023, 0.288, 1.497),
        (-1.668, 0.069, None),  # 25
        (-1.13, 0.06, 1.788),
        (3.739, 0.384, 1.497),
        (-1.715, 0.009, None),
        (8.74, 0.47, 1.497),
        (-1.609, d30, None),  # 30
        (8.055, 0.219, 1.7859),
        (-8.148, 0.392, None),
        (0.0, 3.404, 1.5163),
        (0.0, d34, None),  # 34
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
