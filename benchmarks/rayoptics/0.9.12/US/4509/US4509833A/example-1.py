"""Zoom lens, 13 elements, 100 to 283 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d25
    1: (145.27, 4.04, 126.919992),
    2: (38.93, 26.25, 170.00983),
    3: (2.23, 46.91, 210.094076),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (479.18, 15.36, 1.60311),  # 1
        (-21237.43, 0.52, None),
        (252.81, 6.64, 1.804),
        (74.75, 30.46, None),
        (1101.35, 16.04, 1.63636),  # 5
        (-207.87, 2.7, None),
        (-186.83, 4.85, 1.816),
        (321.36, 4.17, None),
        (123.97, 10.54, 1.80518),
        (231.17, d10, None),  # 10
        (142.08, 11.83, 1.7725),
        (1212.17, 7.64, None),
        (95.57, 13.59, 1.713),
        (282.55, 0.45, None),
        (87.69, 11.11, 1.60311),  # 15
        (183.77, 4.98, None),
        (3926.24, 9.99, 1.84666),
        (59.48, 9.96, None),
        (272.38, 11.18, 1.7495),
        (-158.35, d20, None),  # 20
        (-323.0, 10.2, 1.60342),
        (-180.6, 6.23, 1.79952),
        (230.61, 3.52, None),
        (269.25, 8.94, 1.6398),
        (-277.18, d25, None),  # 25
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
