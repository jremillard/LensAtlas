"""Zoom lens, 15 elements, 1 to 5.555 mm, f/1.6 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.0886, 1.5403, 0.2327, 1.097955),
    2: (1.0061, 0.4061, 0.4493, 1.098023),
    3: (1.5098, 0.2585, 0.0933, 1.097748),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (4.9285, 0.1102, 1.80518),  # 1
        (2.3912, 0.4937, 1.51633),
        (-10.2158, 0.0118, None),
        (2.1242, 0.3622, 1.60311),
        (11.9622, d5, None),  # 5
        (5.575, 0.063, 1.6968),
        (0.9192, 0.272, None),
        (-1.1843, 0.063, 1.6968),
        (1.1848, 0.2283, 1.84666),
        (10.6925, d10, None),  # 10
        (-2.175, 0.0787, 1.713),
        (-40.2989, d12, None),
        (9.2253, 0.3543, 1.6968),
        (-1.7144, 0.0787, None),
        (0.0, 0.148, None),  # 15
        (3.9338, 0.2677, 1.51633),
        (-5.034, 0.1655, None),
        (-1.5193, 0.0866, 1.84666),
        (-2.8503, 0.0118, None),
        (1.5818, 0.3622, 1.60311),  # 20
        (-119.7903, 0.7245, None),
        (-4.6473, 0.063, 1.834),
        (1.4265, 0.0899, None),
        (3.9768, 0.2913, 1.51633),
        (-1.3449, 0.0118, None),  # 25
        (1.9192, 0.252, 1.51742),
        (-1568.5503, 0.315, None),
        (0.0, 0.315, 1.51633),
        (0.0, d29, None),  # 29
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
