"""Symmetrical lens for color copies with a filter in the middle, 280 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 497.82  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (63.5292, 17.97062, 1.63854),  # 1
    (0.0, 3.783808, None),
    (-1047.838, 3.094952, 1.58215),
    (49.63476, 6.988576, None),
    (90.30532, 7.288092, 1.60729),  # 5
    (158.1714, 19.46818, None),
    (0.0, 5.990208, 1.51633),
    (0.0, 14.23674, None),
    (-158.1714, 7.288092, 1.60729),
    (-90.30532, 6.988576, None),  # 10
    (-49.63476, 3.094952, 1.58215),
    (1047.838, 3.783808, None),
    (0.0, 17.97062, 1.63854),
    (-63.5292, 497.82, None),  # 14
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
