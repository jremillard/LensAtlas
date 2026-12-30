"""Copier lens, 8 elements, 99.989 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 184.129  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (31.831, 6.973, 1.7433),  # 1
    (-164.168, 0.047, None),
    (-158.572, 4.571, 1.6134),
    (20.024, 1.236, None),
    (23.571, 1.399, 1.51009),  # 5
    (17.825, 2.915, 1.497),
    (41.459, 0.979, None),
    (0.0, 0.979, None),
    (-41.459, 2.915, 1.497),
    (-17.825, 1.399, 1.51009),  # 10
    (-23.571, 1.236, None),
    (-20.024, 4.571, 1.6134),
    (158.572, 0.047, None),
    (164.168, 6.973, 1.7433),
    (-31.831, 184.129, None),  # 15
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
