"""Telephoto lens, 10 elements, 195 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (91.47, 19.0, 1.43387),  # 1
    (1341.81, 0.3, None),
    (112.65, 14.0, 1.43387),
    (1069.51, 0.3, None),
    (76.05, 13.5, 1.497),  # 5
    (336.53, 3.3, None),
    (21408.78, 5.0, 1.72047),
    (97.23, 7.0, None),
    (41.56, 5.0, 1.55963),
    (33.47, 18.0, None),  # 10
    (-688.87, 7.0, 1.80518),
    (-96.14, 3.0, 1.6134),
    (58.8, 24.7, None),
    (-38.22, 2.5, 1.57041),
    (-572.13, 8.0, 1.618),  # 15
    (-46.35, 0.15, None),
    (111.62, 7.0, 1.618),
    (-194.22, 70.458269, None),  # 18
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
