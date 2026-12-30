"""Zoom lens, 15 elements, 36.2 to 83 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d17, d28
    1: (1.125, 15.907, 6.4, 56.36006),
    2: (11.686, 5.462, 6.284, 56.356876),
    3: (19.856, 1.514, 2.062, 56.354307),
}


def rows(d7, d15, d17, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (103.0, 2.4, 1.80518),  # 1
        (46.4, 7.6, 1.67),
        (147.55, 0.1, None),
        (68.074, 3.29, 1.6968),
        (125.906, 0.1, None),  # 5
        (48.462, 6.62, 1.6968),
        (176.447, d7, None),
        (190.154, 1.6, 1.83481),
        (23.537, 1.71, None),
        (41.016, 1.5, 1.804),  # 10
        (18.511, 4.29, None),
        (-116.602, 1.3, 1.6968),
        (46.053, 0.82, None),
        (29.231, 4.13, 1.84666),
        (-332.559, d15, None),  # 15
        (-32.325, 1.4, 1.6968),
        (-78.297, d17, None),
        (66.059, 3.09, 1.6968),
        (-71.556, 0.1, None),
        (28.242, 4.85, 1.53358),  # 20
        (-35.003, 1.2, 1.804),
        (3895.7, 6.17, None),
        (-209.864, 1.5, 1.84666),
        (32.517, 1.93, None),
        (-71.313, 2.81, 1.618),  # 25
        (-26.887, 0.16, None),
        (41.407, 3.44, 1.618),
        (-135.948, d28, None),  # 28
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
