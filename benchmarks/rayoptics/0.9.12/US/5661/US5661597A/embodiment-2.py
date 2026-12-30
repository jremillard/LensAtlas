"""Telephoto lens, 5 elements, 248.9 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (103.91, 5.09, 1.62299),  # 1
    (-4803.53, 0.19, None),
    (54.77, 8.51, 1.497),
    (-514.24, 9.38, None),
    (-215.3, 2.1, 1.51742),  # 5
    (96.44, 7.98, None),
    (228.79, 1.8, 1.64769),
    (47.07, 21.21, None),
    (0.0, 1.6, 1.51633),
    (0.0, 3.3, 1.4165),  # 10
    (0.0, 1.6, 1.51633),
    (0.0, 20.0, None),
    (0.0, 122.0, 1.56883),
    (0.0, 38.37, None),
    (70.38, 4.0, 1.70154),  # 15
    (240.7, 20.879843, None),  # 16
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
