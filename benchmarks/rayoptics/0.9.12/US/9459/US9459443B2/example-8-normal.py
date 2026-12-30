"""Endoscope objective, 9 elements, 1 mm, f/3.769. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.611, 1.883),  # 1
    (1.7735, 0.7027, None),
    (0.0, 0.8554, None),
    (-4.9355, 0.5652, 1.883),
    (6.8999, 0.1375, None),  # 5
    (0.0, 0.2139, None),
    (0.0, 0.6568, 1.92286),
    (-4.3352, 0.2291, None),
    (-7.28027, 1.222, 1.883),
    (-9.26913, 0.1375, None),  # 10
    (0.0, 0.9165, 1.518),
    (0.0, 0.0458, None),
    (0.0, 0.9013, None),
    (0.0, 0.0458, None),
    (0.0, 1.1915, 1.69895),  # 15
    (-1.6925, 0.3819, 1.883),
    (0.0, 0.0458, None),
    (0.0, 0.0, None),
    (0.0, 0.9318, 1.48749),
    (-2.5754, 0.0153, None),  # 20
    (0.0, 0.0611, None),
    (5.2685, 1.054, 1.48749),
    (-1.8987, 0.4583, 1.92286),
    (-2.9955, 0.8821, None),
    (0.0, 0.0458, None),  # 25
    (0.0, 0.0504, 1.53),
    (0.0, 1.5489, 1.72916),
    (0.0, 0.0215, 1.51),
    (0.0, 3.8647, 1.72916),
    (0.0, 1.2474, None),  # 30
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
