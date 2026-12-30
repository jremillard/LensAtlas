"""Telephoto lens, 12 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (113.55, 19.44, 1.43387),  # 1
    (-334.36, 1.23, None),
    (110.16, 17.91, 1.497),
    (-280.81, 0.43, None),
    (-258.76, 5.63, 1.8061),  # 5
    (373.36, 17.98, None),
    (53.56, 6.14, 1.58913),
    (44.62, 22.54, None),
    (-200.53, 6.14, 1.80518),
    (-73.08, 2.56, 1.6134),  # 10
    (94.71, 31.38, None),
    (867.04, 5.93, 1.69895),
    (-79.27, 2.56, 1.8061),
    (217.33, 11.46, None),
    (58.7, 5.83, 1.618),  # 15
    (399.79, 13.25, None),
    (-161.69, 1.84, 1.5927),
    (63.64, 21.65, None),
    (325.29, 5.12, 1.60729),
    (-151.28, 7.34, None),  # 20
    (145.64, 5.12, 1.618),
    (-503.84, 101.908083, None),  # 22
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
