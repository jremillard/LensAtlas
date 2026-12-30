"""Endoscope objective, 9 elements, 1 mm, f/3.762. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6561, 1.883),  # 1
    (1.922, 0.7557, None),
    (0.0, 0.0492, None),
    (0.0, 0.9841, 1.518),
    (0.0, 0.1698, None),  # 5
    (-5.6263, 0.3856, 1.883),
    (3.396, 0.3075, None),
    (93.7165, 0.7666, 1.92286),
    (-3.7545, 0.7132, None),
    (-79.24365, 0.492, 1.51633),  # 10
    (0.0, 1.5089, None),
    (0.0, 0.0492, None),
    (-62.703, 0.8784, 1.92286),
    (-2.8707, 0.41, 2.0033),
    (8.2363, 0.0328, None),  # 15
    (0.0, 0.0492, None),
    (0.0, 0.7784, 1.48749),
    (-2.3726, 0.082, None),
    (3.6087, 1.2486, 1.48749),
    (-1.8711, 0.492, 1.92286),  # 20
    (-2.9189, 0.7786, None),
    (0.0, 0.0492, None),
    (0.0, 0.0541, 1.53),
    (0.0, 5.9176, 1.72916),
    (0.0, 0.0164, 1.51),  # 25
    (0.0, 0.8201, 1.61062),
    (0.0, 0.328, None),  # 27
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
