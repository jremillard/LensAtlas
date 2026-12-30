"""Reproduction lens, 6 elements, 37.07 mm, f/4.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (13.954, 5.79, 1.6968),  # 1
    (19.636, 0.69, None),
    (-32.67, 1.77, 1.76182),
    (107.889, 0.3, None),
    (0.0, 0.99, None),  # 5
    (22.718, 5.93, 1.7725),
    (-18.701, 0.49, None),
    (-11.563, 4.0, 1.80518),
    (-13.383, 4.53, None),
    (-10.656, 1.24, 1.60342),  # 10
    (-15.797, 0.96, None),
    (-11.383, 1.47, 1.62588),
    (-19.209, 2.3, None),
    (0.0, 0.7, 1.51633),
    (0.0, 1.3, None),  # 15
    (0.0, 0.7, 1.51633),
    (0.0, 18.453631, None),  # 17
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
