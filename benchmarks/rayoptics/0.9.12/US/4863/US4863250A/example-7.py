"""Laser scanning lens, 7 elements, 750.7 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-108.692, 19.2, 1.50977),  # 1
    (-3306.621, 6.8, None),
    (-601.838, 33.47, 1.48749),
    (-172.232, 2.0, None),
    (3551.572, 27.79, 1.8044),  # 5
    (-226.013, 70.98, None),
    (-220.019, 12.0, 1.80518),
    (-5930.015, 26.78, None),
    (-5458.181, 34.36, 1.72916),
    (-364.192, 695.12, None),  # 10
    (0.0, 60.9, 1.51633),
    (-1279.349, 8.0, None),
    (1279.349, 60.9, 1.51633),
    (0.0, 181.0897, None),  # 14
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
