"""Endoscope objective, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5069, 1.883),  # 1
    (1.1077, 0.4562, None),
    (0.0, 0.2661, None),
    (-2.9644, 0.7604, 1.92286),
    (-5.5764, 0.1267, None),  # 5
    (10.5406, 0.697, 1.84666),
    (-4.7006, 0.4623, None),
    (-8.6485, 0.3168, 1.883),
    (-10.078, 0.0887, None),
    (0.0, 1.0139, None),  # 10
    (23.8606, 0.7604, 1.6516),
    (-2.8896, 0.038, None),
    (0.0, 0.0887, None),
    (3.3217, 1.0773, 1.58913),
    (-2.1127, 0.4436, 1.92286),  # 15
    (-6.0136, 0.1267, None),
    (0.0, 0.038, None),
    (0.0, 0.7604, 1.518),
    (0.0, 0.5235, None),
    (0.0, 0.8872, 1.51633),  # 20
    (0.0, 0.0127, 1.513),
    (0.0, 0.8872, 1.506),  # 22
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
