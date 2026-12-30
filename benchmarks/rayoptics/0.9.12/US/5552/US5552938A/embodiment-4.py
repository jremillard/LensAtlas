"""Projection lens, 9 elements, 62.4 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-100.316, 3.0, 1.60311),  # 1
    (64.196, 6.0, None),
    (85.747, 11.51, 1.60311),
    (-85.748, 35.0, None),
    (0.0, 15.0, None),  # 5
    (56.769, 6.4, 1.7725),
    (-1514.17, 0.2, None),
    (84.532, 3.52, 1.7859),
    (237.71, 9.72, None),
    (-425.9, 2.0, 1.80518),  # 10
    (42.141, 12.69, None),
    (-27.635, 2.0, 1.64769),
    (-6885.777, 1.75, None),
    (-171.971, 11.85, 1.6968),
    (-37.828, 0.2, None),  # 15
    (1389.573, 8.38, 1.6968),
    (-84.844, 0.2, None),
    (83.352, 8.91, 1.6968),
    (0.0, 5.0, None),
    (0.0, 59.2, 1.51633),  # 20
    (0.0, 0.034957, None),  # 21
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
