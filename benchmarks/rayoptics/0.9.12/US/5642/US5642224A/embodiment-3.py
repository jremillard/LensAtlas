"""Zoom lens, 10 elements, 83.2 to 166 mm, f/4.62 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d13, d17
    1: (1.96, 25.24, 0.336, 20.313, 40.144112),
    2: (35.092, 10.84, 14.727, 5.922, 54.536421),
}


def rows(d4, d7, d10, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (52.733, 1.8, 1.79504),  # 1
        (38.91, 0.43, None),
        (41.785, 5.3, 1.59319),
        (-430.357, d4, None),
        (-48.679, 1.1, 1.84042),  # 5
        (35.75, 3.0, 1.80518),
        (-1346.158, d7, None),
        (-166.474, 1.1, 1.84666),
        (73.573, 5.5, 1.60311),
        (-32.325, d10, None),  # 10
        (32.688, 5.8, 1.53172),
        (-34.756, 1.0, 1.834),
        (-104.388, d13, None),
        (-128.191, 2.8, 1.80518),
        (-30.24, 1.1, None),  # 15
        (-28.083, 1.2, 1.77279),
        (39.596, d17, None),  # 17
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
print(json.dumps(out))
