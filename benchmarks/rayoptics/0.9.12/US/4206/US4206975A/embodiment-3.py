"""Reproduction lens, 6 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 8.932737  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (1.8926, 0.1693, 1.51633),  # 1
    (0.7632, 0.4423, None),
    (0.742, 0.2531, 1.72),
    (-3.7573, 0.1484, None),
    (-0.4938, 0.0537, 1.74077),  # 5
    (1.7639, 0.0288, None),
    (-3.1687, 0.1399, 1.755),
    (-0.5128, 0.033, None),
    (9.9423, 0.1146, 1.755),
    (-1.4353, 0.0775, None),  # 10
    (2.3422, 0.0855, 1.53172),
    (1.7397, 0.8968, None),
    (0.0, 0.0425, 1.51633),
    (0.0, 0.000127, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
