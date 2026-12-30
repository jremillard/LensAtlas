"""Telephoto lens, 12 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (103.85, 19.43, 1.43387),  # 1
    (-460.24, 1.23, None),
    (97.53, 17.9, 1.497),
    (-290.78, 0.81, None),
    (-269.14, 5.63, 1.8061),  # 5
    (387.47, 10.6, None),
    (50.65, 6.14, 1.58913),
    (41.76, 24.02, None),
    (-263.32, 6.14, 1.80518),
    (-75.11, 2.56, 1.6134),  # 10
    (81.66, 29.72, None),
    (320.07, 6.14, 1.58921),
    (-61.63, 2.05, 1.816),
    (177.28, 11.07, None),
    (181.99, 3.58, 1.497),  # 15
    (-196.0, 4.87, None),
    (-45.99, 1.84, 1.76182),
    (-252.61, 10.09, None),
    (-133.98, 5.11, 1.7859),
    (-52.13, 0.1, None),  # 20
    (257.84, 4.09, 1.5927),
    (-176.36, 124.895876, None),  # 22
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
