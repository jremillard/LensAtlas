"""Projection lens, 15 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (54.126, 3.09, 1.5168),  # 1
    (407.176, 1.18, None),
    (34.937, 1.2, 1.80518),
    (11.134, 4.93, None),
    (360.911, 1.2, 1.8042),  # 5
    (22.952, 3.11, None),
    (-38.666, 1.8, 1.8042),
    (35.034, 6.53, 1.61293),
    (-23.535, 0.2, None),
    (-815.522, 5.1, 1.80518),  # 10
    (-42.399, 3.69, None),
    (-20.797, 3.94, 1.497),
    (-17.121, 27.57, None),
    (-44.973, 3.01, 1.497),
    (-21.86, 0.2, None),  # 15
    (-518.124, 3.38, 1.8042),
    (-51.115, 2.72, None),
    (-18.132, 1.0, 1.8045),
    (24.995, 5.67, 1.62004),
    (-39.878, 0.2, None),  # 20
    (59.652, 6.1, 1.497),
    (-22.8, 0.2, None),
    (55.783, 1.2, 1.8061),
    (17.773, 7.07, 1.48749),
    (-115.984, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6151996, None),  # 29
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
