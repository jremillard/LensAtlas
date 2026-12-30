"""Camera lens, 9 elements, 8.119 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.41  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (31.69961, 3.701, 1.51633),  # 1
    (-691.64231, 0.785, None),
    (12.46968, 2.95, 1.7725),
    (6.16213, 3.106, None),
    (0.0, 2.206, 1.51742),  # 5
    (-19.81483, 0.82, None),
    (-10.37194, 0.9, 1.52249),
    (7.86724, 3.108, None),
    (14.34888, 4.35, 1.801),
    (-24.17972, 2.309, None),  # 10
    (0.0, 2.01, None),
    (-218.56585, 0.7, 1.92286),
    (13.93691, 0.45, None),
    (74.04006, 2.6, 1.71299),
    (-13.09259, 0.1, None),  # 15
    (11.82093, 0.71, 1.7495),
    (7.82369, 5.268, 1.71299),
    (-35.8655, 2.0, None),
    (0.0, 0.8, 1.51633),
    (0.0, 7.338399, None),  # 20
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
