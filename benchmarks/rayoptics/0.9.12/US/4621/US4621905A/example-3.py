"""Zoom lens, 14 elements, 1 to 5.7 mm, f/1.2 to 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1809, 2.5863, 0.3392, 0.758912),
    2: (1.9063, 0.6451, 0.5549, 0.760108),
    3: (2.6234, 0.3349, 0.148, 0.763964),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (15.869, 0.22, 1.80518),  # 1
        (4.706, 0.89, 1.60311),
        (-10.042, 0.02, None),
        (3.39, 0.49, 1.6968),
        (8.513, d5, None),  # 5
        (8.376, 0.11, 1.7725),
        (1.593, 0.39, None),
        (-1.969, 0.11, 1.7725),
        (1.97, 0.36, 1.84666),
        (-22.569, d10, None),  # 10
        (-2.486, 0.11, 1.6968),
        (-34.787, d12, None),
        (9.797, 0.48, 1.713),
        (-2.477, 0.47, None),
        (0.0, 0.23, None),  # 15
        (4.97, 0.34, 1.713),
        (-16.154, 0.27, None),
        (-2.064, 0.11, 1.84666),
        (-4.127, 0.02, None),
        (1.993, 0.4, 1.6968),  # 20
        (8.8, 0.91, None),
        (3.283, 0.11, 1.80518),
        (1.23, 0.29, None),
        (-6.356, 0.31, 1.51633),
        (-2.066, 0.02, None),  # 25
        (1.483, 0.39, 1.60311),
        (-132.819, 0.22, None),
        (0.0, 0.62, 1.516633),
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
