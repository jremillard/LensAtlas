"""Projection lens, 7 elements, 1 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.4616, 0.1423, 1.72),  # 1
    (-2.5065, 0.1625, None),
    (-0.4707, 0.0522, 1.80518),
    (0.6353, 0.1537, None),
    (-0.5035, 0.1863, 1.60311),  # 5
    (-0.5187, 0.0037, None),
    (3.1351, 0.1227, 1.757),
    (-1.4508, 0.0037, None),
    (2.1422, 0.1286, 1.697),
    (-1.3417, 0.1032, 1.72825),  # 10
    (27.4187, 0.0895, None),
    (0.7259, 0.1182, 1.7725),
    (1.2478, 0.4359178, None),  # 13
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
