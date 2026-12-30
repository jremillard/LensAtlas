"""Telephoto lens, 15 elements, 490.62 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (229.536, 14.2, 1.496999),  # 1
    (-687.246, 49.95, None),
    (108.775, 13.3, 1.496999),
    (773.53, 3.0, None),
    (-810.671, 5.0, 1.834807),  # 5
    (203.718, 21.03, None),
    (98.885, 13.5, 1.43387),
    (-1780.918, 0.54, None),
    (74.787, 8.0, 1.51633),
    (52.572, 21.93, None),  # 10
    (374.703, 5.7, 1.805181),
    (-151.41, 3.0, 1.834),
    (111.422, 83.31, None),
    (0.0, 3.0, None),
    (106.903, 2.0, 1.846658),  # 15
    (54.226, 9.0, 1.617722),
    (-69.348, 2.0, 1.698947),
    (-220.9, 2.0, None),
    (139.053, 3.8, 1.805177),
    (-154.44, 1.8, 1.603112),  # 20
    (46.963, 4.46, None),
    (-93.888, 1.8, 1.651597),
    (111.389, 2.01, None),
    (103.442, 4.0, 1.572501),
    (-949.623, 3.84, None),  # 25
    (100.368, 4.0, 1.772499),
    (719.633, 5.0, None),
    (0.0, 50.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 72.980026, None),  # 30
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
