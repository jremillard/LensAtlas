"""Telephoto lens, 12 elements, 300 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (143.171, 9.3, 1.497),  # 1
    (-294.215, 0.3, None),
    (54.539, 12.96, 1.43387),
    (854.847, 1.18, None),
    (-2403.32, 3.7, 1.834),  # 5
    (126.233, 33.28, None),
    (115.068, 6.74, 1.80518),
    (-81.765, 2.8, 1.72),
    (44.52, 4.55, None),
    (-3516.11, 2.2, 1.7725),  # 10
    (89.638, 4.0, None),
    (89.93, 6.3, 1.48749),
    (-136.181, 0.1, None),
    (53.595, 8.68, 1.589),
    (-78.856, 2.2, 1.80518),  # 15
    (439.762, 7.51, None),
    (866.748, 3.4, 1.56732),
    (-72.819, 6.5, None),
    (-63.64, 2.1, 1.7725),
    (59.96, 24.5, None),  # 20
    (69.898, 3.5, 1.72825),
    (160.599, 85.198045, None),  # 22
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
