"""Telecentric projection lens for liquid crystal panels, f = 99.3 mm, F/3.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (6.613, 57.983),
    2: (7.052, 66.333),
    3: (8.119, 86.606),
}


def rows(d11, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (145.72, 3.75, 1.51633),  # 1
        (31.346, 17.395, None),
        (42.314, 3.75, 1.51633),
        (33.27, 13.955, None),
        (86.95, 8.55, 1.70154),  # 5
        (-86.95, 9.225, None),
        (-65.785, 9.8, 1.70154),
        (-27.473, 4.0, 1.84666),
        (-40.656, 27.69, None),
        (-34.543, 3.75, 1.84666),  # 10
        (-43.745, d11, None),
        (-354.46, 3.75, 1.84666),
        (101.56, 10.29, None),
        (-145.22, 7.65, 1.62041),
        (-58.31, d15, None),  # 15
        (170.24, 16.0, 1.65844),
        (-224.46, 9.135, None),
        (0.0, 63.715, 1.51633),
        (0.0, 10.13275, None),  # 19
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
