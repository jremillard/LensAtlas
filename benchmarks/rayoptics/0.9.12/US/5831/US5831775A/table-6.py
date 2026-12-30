"""Telephoto lens, 10 elements, 105 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (88.674, 4.3, 1.6935),  # 1
    (-717.85, 0.1, None),
    (36.5, 6.0, 1.6935),
    (83.387, 1.9, None),
    (178.643, 2.0, 1.64831),  # 5
    (29.957, 30.61, None),
    (-26.755, 2.0, 1.64831),
    (-270.0, 7.5, 1.6935),
    (-36.626, 0.1, None),
    (385.955, 4.3, 1.72),  # 10
    (-66.238, 3.31, None),
    (-93.0, 3.5, 1.80518),
    (-53.686, 12.66, None),
    (-38.635, 2.0, 1.79631),
    (96.487, 1.5, None),  # 15
    (89.922, 4.2, 1.7481),
    (-83.0, 1.0, None),
    (-83.0, 2.5, 1.75692),
    (-108.548, 41.625757, None),  # 19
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
