"""Telephoto lens, 15 elements, 390.09 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (270.27, 14.5, 1.48749),  # 1
    (-835.232, 31.14, None),
    (138.907, 20.35, 1.43387),
    (-523.327, 0.19, None),
    (-499.366, 4.3, 1.72047),  # 5
    (310.896, 27.04, None),
    (96.687, 14.92, 1.43387),
    (664.543, 0.24, None),
    (63.598, 6.0, 1.51633),
    (51.493, 24.99, None),  # 10
    (461.177, 5.35, 1.80809),
    (-178.181, 3.2, 1.834),
    (117.578, 73.69, None),
    (0.0, 10.03, None),
    (285.718, 7.19, 1.72916),  # 15
    (-69.727, 2.18, 1.84666),
    (-247.741, 0.84, None),
    (81.104, 5.31, 1.84666),
    (-151.144, 2.0, 1.6968),
    (41.763, 5.33, None),  # 20
    (-163.217, 1.7, 1.883),
    (95.192, 2.18, None),
    (93.284, 5.74, 1.834),
    (-356.898, 8.32, None),
    (63.599, 9.04, 1.7495),  # 25
    (-95.263, 1.87, 1.80809),
    (101.811, 11.05, None),
    (0.0, 2.2, 1.48749),
    (0.0, 66.749306, None),  # 29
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
