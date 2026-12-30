"""Photographic lens, 8 elements, 13.3 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.66  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.37, 3.7, 1.80518),  # 1
    (-1299.57, 0.15, None),
    (47.17, 1.9, 1.804),
    (15.07, 20.92, None),
    (-12.68, 3.35, 1.51633),  # 5
    (-31.75, 9.94, None),
    (0.0, 2.7, None),
    (-1222.08, 4.4, 1.7725),
    (-37.86, 0.15, None),
    (20.72, 4.3, 1.60311),  # 10
    (116.61, 1.69, None),
    (152.75, 1.7, 1.84666),
    (18.52, 2.17, None),
    (87.43, 3.5, 1.60311),
    (-42.45, 0.15, None),  # 15
    (19.55, 3.7, 1.60311),
    (6470.68, 14.0, None),
    (0.0, 5.4, 1.51633),
    (0.0, 6.141511, None),  # 19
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
