"""Telephoto lens, 12 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (105.55, 18.85, 1.43387),  # 1
    (-471.95, 1.22, None),
    (104.11, 16.3, 1.497),
    (-623.4, 4.21, None),
    (-339.19, 5.6, 1.72047),  # 5
    (257.2, 15.28, None),
    (52.16, 6.11, 1.58913),
    (43.31, 31.15, None),
    (-185.15, 6.11, 1.80518),
    (-61.14, 2.55, 1.6134),  # 10
    (86.48, 28.21, None),
    (573.71, 6.42, 1.5927),
    (-53.11, 2.55, 1.7725),
    (270.99, 11.67, None),
    (48.54, 6.62, 1.618),  # 15
    (646.86, 10.22, None),
    (-155.78, 2.55, 1.72047),
    (54.73, 19.21, None),
    (251.7, 5.6, 1.60311),
    (-117.86, 4.95, None),  # 20
    (110.83, 5.6, 1.618),
    (-785.11, 89.731786, None),  # 22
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
