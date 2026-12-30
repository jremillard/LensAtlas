"""Reproduction lens, 6 elements, 169 mm, f/6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (3.886, 9.475, 10.704, 2.657, 485.1816),
    2: (0.5, 12.861, 12.861, 0.5, 354.2441),
    3: (2.657, 10.704, 9.475, 3.886, 226.5556),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-60.832, 3.0, 1.53172),  # 1
        (1805.172, d2, None),
        (152.751, 10.23, 1.713),
        (-72.12, d4, None),
        (-47.409, 7.909, 1.7552),  # 5
        (-63.844, 0.5, None),
        (0.0, 0.5, None),
        (63.844, 7.909, 1.7552),
        (47.409, d9, None),
        (72.12, 10.23, 1.713),  # 10
        (-152.751, d11, None),
        (-1805.172, 3.0, 1.53172),
        (60.832, d13, None),  # 13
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
