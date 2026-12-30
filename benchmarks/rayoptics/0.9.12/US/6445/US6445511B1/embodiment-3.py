"""Telephoto lens, 10 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.3784, 0.05211, 1.48749),  # 1
    (-7.9197, 0.00218, None),
    (0.2384, 0.06301, 1.497),
    (-4.3965, 0.01516, 1.65412),
    (0.4633, 0.00095, None),  # 5
    (0.1977, 0.03477, 1.58144),
    (0.1347, 0.05212, None),
    (1.2778, 0.02369, 1.80518),
    (-0.8199, 0.01421, 1.816),
    (0.3148, 0.10896, None),  # 10
    (0.0, 0.06083, None),
    (-0.3859, 0.02762, 1.71736),
    (0.3859, 0.03463, 1.804),
    (-0.7449, 0.02951, None),
    (0.905, 0.02823, 1.80518),  # 15
    (0.3313, 0.04737, 1.74),
    (-0.7742, 0.4594, None),  # 17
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
