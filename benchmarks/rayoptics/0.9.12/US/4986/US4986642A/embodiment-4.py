"""Endoscope objective, 6 elements, 1 mm, f/8.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1138, 1.883),  # 1
    (0.4116, 0.1434, None),
    (0.7405, 0.3301, 1.72825),
    (-0.5552, 0.0911, 1.72916),
    (1.5126, 0.0455, None),  # 5
    (0.0, 0.3415, 1.51633),
    (0.0, 0.0455, None),
    (0.0, 0.1707, 1.51633),
    (-0.6941, 0.148, None),
    (1.4316, 0.2504, 1.51633),  # 10
    (-0.7847, 0.1366, None),
    (-0.6779, 0.0911, 1.84666),
    (-1.4783, 0.148, None),
    (0.0, 0.7967, 1.54869),
    (0.0, 1.4466, 1.68893),  # 15
    (0.0, 0.0046, None),
    (0.0, 0.5566, 1.68893),
    (0.0, -0.095176, None),  # 18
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
