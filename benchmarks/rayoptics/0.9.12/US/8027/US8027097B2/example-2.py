"""Tele extender behind the lens, 9 elements, 1.94 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -48.99  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (45.93, 1.6, 1.883),  # 1
    (23.101, 1.89, None),
    (35.791, 7.75, 1.60342),
    (-46.003, 2.3, None),
    (-57.853, 1.2, 1.7725),  # 5
    (44.676, 8.2, 1.69895),
    (-18.887, 1.2, 1.883),
    (64.81, 6.05, None),
    (59.425, 5.0, 1.65412),
    (-86.355, 2.0, 1.84666),  # 10
    (95.171, 3.62, None),
    (-205.306, 6.09, 1.65412),
    (-25.723, 0.2, None),
    (-77.301, 1.55, 1.84666),
    (-553.877, 58.75834, None),  # 15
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
