"""Telephoto lens, 10 elements, 200 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (142.414, 8.84, 1.48749),  # 1
    (-297.975, 0.2, None),
    (47.426, 11.74, 1.56907),
    (155.076, 0.5, None),
    (45.365, 7.08, 1.56907),  # 5
    (80.705, 2.0, None),
    (142.66, 2.5, 1.62588),
    (29.214, 24.11, None),
    (373.239, 3.2, 1.783),
    (-127.548, 2.0, 1.7725),  # 10
    (63.192, 16.84, None),
    (-107.766, 2.0, 1.51633),
    (1895.17, 13.74, None),
    (-30.559, 2.0, 1.48749),
    (-34.201, 12.24, None),  # 15
    (-263.495, 3.72, 1.48749),
    (-63.294, 23.81, None),
    (82.536, 5.0, 1.48749),
    (-541.377, 55.009947, None),  # 19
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
