"""Zoom projection lens, 10 elements, 90 to 34.2 mm, f/11 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18, d20
    1: (1.0, 36.03, -0.009496155),
    2: (11.52, 15.79, -0.09885147),
    3: (30.35, 3.74, -0.005637944),
}


def rows(d4, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-39.41, 1.2, 1.72),  # 1
        (178.4, 0.85, 1.7985),
        (-446.62, 0.45, None),
        (0.0, d4, None),
        (71.47, 3.92, 1.5014),  # 5
        (-87.91, 0.3, None),
        (17.82, 7.8, 1.4952),
        (-163.34, 0.23, None),
        (16.3, 6.5, 1.4983),
        (-37.88, 1.52, 1.9135),  # 10
        (14.36, 2.68, None),
        (30.85, 6.0, 1.6734),
        (-12.05, 1.58, 1.9326),
        (-40.12, 6.34, None),
        (-14.76, 1.99, 1.7725),  # 15
        (89.95, 2.4, None),
        (74.66, 5.68, 1.6734),
        (-44.0, d18, None),
        (0.0, 3.0, 1.5168),
        (0.0, d20, None),  # 20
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
