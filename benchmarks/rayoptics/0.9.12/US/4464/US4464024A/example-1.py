"""Reproduction lens, 6 elements, 1 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.05  # no value depends on it
DISTANCE = 23.8416  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.46185, 0.0788, 1.64769),  # 1
    (-2.10609, 0.0331, None),
    (-0.70501, 0.036, 1.74077),
    (0.51943, 0.1007, None),
    (-1.44966, 0.1587, 1.7859),  # 5
    (-0.5408, 0.0052, None),
    (1.28886, 0.1627, 1.7725),
    (-0.45533, 0.0497, 1.6668),
    (-6.9689, 0.1715, None),
    (3.71322, 0.0497, 1.53996),  # 10
    (0.66796, 0.536374, None),
    (0.0, 0.1162, 1.51633),
    (0.0, 0.0, None),  # 13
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
