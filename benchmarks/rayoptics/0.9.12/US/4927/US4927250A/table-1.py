"""Stabilised video zoom lens at its wide angle end, 8.8 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.44  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.0, 1.51633),  # 1
    (0.0, 3.5, 1.4059),
    (0.0, 1.0, 1.51633),
    (0.0, 2.3, None),
    (131.05, 2.0, 1.80518),  # 5
    (41.287, 8.1, 1.60311),
    (-102.213, 0.15, None),
    (32.037, 4.5, 1.6968),
    (96.6, 1.597, None),
    (90.607, 1.0, 1.7725),  # 10
    (14.094, 3.86, None),
    (-17.7, 1.0, 1.735),
    (17.707, 3.2, 1.84666),
    (-320.118, 22.796, None),
    (-22.01, 1.0, 1.6968),  # 15
    (-280.077, 3.16, None),
    (63.7, 4.2, 1.713),
    (-25.615, 0.2, None),
    (-2809.374, 6.0, 1.51633),
    (0.0, 4.8, None),  # 20
    (0.0, 2.05, None),
    (40.769, 3.0, 1.744),
    (-65515.324, 2.86, None),
    (-17.799, 1.0, 1.84666),
    (-32.998, 0.15, None),  # 25
    (20.41, 3.9, 1.6968),
    (213.229, 8.63, None),
    (32.539, 1.1, 1.80518),
    (11.908, 2.7, None),
    (-48.824, 2.5, 1.51633),  # 30
    (-20.856, 0.15, None),
    (16.092, 4.2, 1.72151),
    (-114.18, 0.5, None),
    (0.0, 0.75, 1.80518),
    (12.498, 8.25, 1.804),  # 35
    (0.0, 3.0, None),
    (0.0, 5.5, 1.51633),
    (0.0, 1.28907, None),  # 38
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
