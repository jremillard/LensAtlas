"""Zoom lens, 12 elements, 82.5 to 55 mm, f/2.97 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d26
    1: (3.0, 23.069, 10.751257),
    2: (20.043, 9.98, 10.750202),
    3: (34.652, 2.5, 10.74983),
}


def rows(d6, d12, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (230.274, 4.0, 1.62041),  # 1
        (43.747, 12.992, None),
        (54.128, 7.0, 1.84666),
        (70.294, 5.5, None),
        (878.85, 3.0, 1.62041),  # 5
        (199.785, d6, None),
        (72.66, 5.0, 1.618),
        (-220.035, 0.5, None),
        (87.713, 3.0, 1.84666),
        (43.317, 2.0, None),  # 10
        (48.919, 7.0, 1.618),
        (-277.691, d12, None),
        (37.693, 6.0, 1.84666),
        (107.578, 2.0, None),
        (103.889, 3.0, 1.80741),  # 15
        (31.574, 12.0, None),
        (-68.013, 4.0, 1.84666),
        (73.566, 14.0, None),
        (-488.89, 9.0, 1.62041),
        (-57.701, 0.1, None),  # 20
        (134.275, 9.0, 1.62041),
        (-208.852, 0.1, None),
        (70.235, 9.0, 1.5168),
        (525.351, 5.0, None),
        (0.0, 40.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
