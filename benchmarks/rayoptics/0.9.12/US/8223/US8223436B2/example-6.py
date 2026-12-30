"""Tele extender behind the lens, 10 elements, 1.98 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -48.99  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (87.692, 1.5, 1.883),  # 1
    (25.847, 1.15, None),
    (35.435, 4.5, 1.5927),
    (-76.222, 2.75, None),
    (4295.09, 2.8, 1.84666),  # 5
    (-158.452, 1.5, 1.883),
    (19.452, 5.15, 1.72825),
    (254.19, 5.0, None),
    (-48.885, 1.7, 1.84666),
    (-80.793, 4.46, None),  # 10
    (89.139, 6.26, 1.65412),
    (-30.677, 1.5, 1.84666),
    (5687.213, 1.9, None),
    (-123.647, 5.68, 1.69895),
    (-28.615, 0.15, None),  # 15
    (-118.232, 1.8, 1.883),
    (119.193, 58.60689, None),  # 17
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
