"""Zoom lens, 11 elements, 48.32 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (136.9, 4.3, 1.8044),  # 1
    (493.22, 0.1, None),
    (102.53, 2.3, 1.7995),
    (23.1, 10.36, None),
    (-191.0, 1.9, 1.6127),  # 5
    (38.98, 1.58, None),
    (35.87, 4.9, 1.8044),
    (490.18, 0.8, None),
    (52.693, 3.2, 1.6968),
    (-150.595, 2.7, None),  # 10
    (32.996, 6.95, 1.6968),
    (-25.5, 3.51, 1.7432),
    (-109.82, 2.57, None),
    (-38.396, 1.93, 1.7495),
    (39.54, 1.8, None),  # 15
    (226.35, 1.69, 1.80518),
    (40.176, 1.79, None),
    (-89.4, 2.31, 1.6779),
    (-34.09, 0.1, None),
    (208.858, 3.8, 1.51633),  # 20
    (-26.8, 51.14295, None),  # 21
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
