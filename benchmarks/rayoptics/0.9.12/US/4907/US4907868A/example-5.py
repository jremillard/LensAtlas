"""Telephoto lens, 12 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (97.88, 19.44, 1.43387),  # 1
    (-630.88, 1.23, None),
    (94.95, 19.13, 1.497),
    (-318.56, 1.14, None),
    (-284.75, 5.63, 1.7859),  # 5
    (305.84, 0.51, None),
    (52.82, 6.14, 1.60342),
    (42.62, 39.76, None),
    (-353.43, 6.14, 1.80518),
    (-94.16, 2.56, 1.6134),  # 10
    (80.7, 30.0, None),
    (1142.13, 5.83, 1.5927),
    (-52.75, 0.02, None),
    (-54.94, 2.05, 1.7725),
    (188.55, 6.74, None),  # 15
    (149.91, 4.09, 1.497),
    (-147.38, 2.52, None),
    (-49.73, 1.53, 1.72047),
    (-2047.48, 14.64, None),
    (-166.11, 5.11, 1.6968),  # 20
    (-53.67, 0.1, None),
    (174.48, 4.09, 1.618),
    (-292.28, 120.025527, None),  # 23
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
