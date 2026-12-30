"""Reproduction lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.8, 6.01, 1.804),  # 1
    (113.77, 1.1, None),
    (40.89, 4.69, 1.4985),
    (0.0, 0.0, None),
    (0.0, 1.48, 1.7254),  # 5
    (24.58, 11.91, None),
    (0.0, 11.92, None),
    (-14.8, 1.45, 1.7254),
    (-33.01, 0.0, None),
    (-33.01, 5.73, 1.4985),  # 10
    (-19.2, 0.69, None),
    (-93.51, 4.71, 1.804),
    (-36.06, 143.585, None),  # 13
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
