"""Laser scanning lens, 8 elements, 750.65 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-118.298, 10.0, 1.58913),  # 1
    (1807.895, 8.11, 1.68893),
    (-893.566, 9.62, None),
    (-232.653, 38.45, 1.497),
    (-175.708, 1.0, None),  # 5
    (5316.991, 26.04, 1.7725),
    (-267.213, 7.12, None),
    (2922.684, 39.84, 1.497),
    (-228.526, 31.42, None),
    (-206.286, 13.0, 1.74),  # 10
    (-730.225, 738.62, None),
    (0.0, 62.97, 1.51633),
    (-1227.262, 8.0, None),
    (1227.262, 62.97, 1.51633),
    (0.0, 153.3942, None),  # 15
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
