"""Endoscope objective, 8 elements, 1 mm, f/3.787. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6131, 1.883),  # 1
    (1.7879, 0.6897, None),
    (0.0, 0.5749, None),
    (0.0, 0.9196, 1.518),
    (0.0, 0.3832, None),  # 5
    (-6.8635, 0.4598, 1.883),
    (3.5076, 0.3832, None),
    (-35.3125, 0.751, 1.92286),
    (-3.0759, 0.5044, None),
    (-8.11519, 0.4598, 1.51633),  # 10
    (-9.67274, 1.4035, None),
    (0.0, 0.1533, None),
    (-10.885, 0.9043, 1.53172),
    (-1.7164, 0.3832, 2.0033),
    (-2.2765, 0.0766, None),  # 15
    (5.5291, 0.9196, 1.48749),
    (-2.1547, 0.4598, 1.92286),
    (-3.7217, 0.7231, None),
    (0.0, 0.046, None),
    (0.0, 0.0506, 1.53),  # 20
    (0.0, 5.5298, 1.72916),
    (0.0, 0.0153, 1.51),
    (0.0, 0.7663, 1.61062),
    (0.0, 0.3065, None),  # 24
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
