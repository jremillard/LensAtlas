"""Tele extender behind the lens, 9 elements, 1.95 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -48.99  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (45.838, 1.6, 1.883),  # 1
    (23.277, 1.8, None),
    (35.275, 7.21, 1.60342),
    (-47.454, 2.61, None),
    (-56.981, 1.2, 1.7725),  # 5
    (44.889, 8.2, 1.69895),
    (-19.036, 1.2, 1.883),
    (58.668, 4.77, None),
    (57.612, 5.0, 1.6134),
    (-120.184, 2.0, 1.84666),  # 10
    (111.953, 5.21, None),
    (-155.434, 6.09, 1.6134),
    (-25.349, 0.2, None),
    (-87.97, 1.55, 1.84666),
    (-457.285, 58.72673, None),  # 15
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
