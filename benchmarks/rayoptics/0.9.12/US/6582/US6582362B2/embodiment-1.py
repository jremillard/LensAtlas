"""Endoscope objective, 7 elements, 1.01 mm, f/12.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1621, 1.883),  # 1
    (0.4866, 0.4764, None),
    (2.6185, 1.1178, 1.72916),
    (-1.033, 0.0322, None),
    (0.0, 0.0, None),  # 5
    (0.0, 0.054, 1.74),
    (0.0, 0.0178, 1.62),
    (-1.8909, 0.1351, 1.56384),
    (1.8909, 0.0178, 1.62),
    (0.0, 0.054, 1.74),  # 10
    (0.0, 0.0162, None),
    (0.0, 0.2161, 1.52287),
    (0.0, 0.0162, None),
    (0.0, 0.335, 1.51399),
    (0.0, 0.3241, None),  # 15
    (4.1441, 0.7982, 1.72916),
    (-0.8104, 0.1719, 1.80518),
    (-116.1002, 0.0614, None),
    (0.0, 0.2161, 1.52287),
    (0.0, 0.5272, None),  # 20
    (0.0, 0.3782, 1.51633),
    (0.0, 0.7675, 1.52287),
    (0.0, 0.02224025, None),  # 23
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
