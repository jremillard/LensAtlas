"""Projection lens, 15 elements, 16 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (72.078, 3.0, 1.5168),  # 1
    (1000.129, 1.2, None),
    (32.331, 1.31, 1.80518),
    (11.85, 4.7, None),
    (143.706, 1.21, 1.7725),  # 5
    (20.097, 3.51, None),
    (-37.689, 1.8, 1.8042),
    (42.348, 6.72, 1.62004),
    (-21.792, 1.04, None),
    (262.058, 5.0, 1.80518),  # 10
    (-72.385, 3.88, None),
    (-18.963, 2.94, 1.713),
    (-17.333, 26.11, None),
    (-68.618, 5.0, 1.5168),
    (-26.651, 0.2, None),  # 15
    (1006.199, 3.45, 1.5168),
    (-53.317, 2.41, None),
    (-21.474, 1.03, 1.8042),
    (37.794, 4.67, 1.5168),
    (-45.08, 0.2, None),  # 20
    (62.112, 6.0, 1.713),
    (-32.937, 0.2, None),
    (59.382, 1.2, 1.8061),
    (17.519, 7.45, 1.48749),
    (-89.381, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6310482, None),  # 29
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
