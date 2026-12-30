"""Telephoto lens, 14 elements, 300.023 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (190.726, 9.5, 1.43875),  # 1
    (-169.51, 1.0, None),
    (125.758, 6.7, 1.48749),
    (2432.674, 4.0, None),
    (-211.341, 3.5, 1.8061),  # 5
    (485.633, 45.0, None),
    (81.384, 6.8, 1.48749),
    (-1094.089, 0.3, None),
    (54.434, 3.0, 1.6727),
    (44.828, 22.0, None),  # 10
    (477.097, 3.0, 1.80518),
    (-263.332, 2.0, 1.6968),
    (81.665, 25.5, None),
    (69.592, 1.6, 1.84666),
    (31.391, 5.8, 1.60323),  # 15
    (-197.241, 7.0, None),
    (58.469, 4.0, 1.80518),
    (-109.373, 1.5, 1.6968),
    (26.918, 5.2, None),
    (-57.599, 1.5, 1.7725),  # 20
    (111.442, 1.5, None),
    (54.121, 7.8, 1.6968),
    (-36.944, 1.8, 1.85026),
    (-88.676, 80.004186, None),  # 24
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
