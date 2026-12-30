"""Zoom lens, 12 elements, 1 to 2.85 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d25
    1: (0.21, 1.4, 0.25, 0.38, 0.5534904),
    2: (0.91, 0.71, 0.54, 0.09, 0.5502834),
    3: (1.33, 0.28, 0.25, 0.38, 0.5523833),
}


def rows(d5, d10, d11, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (6.712, 0.13, 1.80518),  # 1
        (2.88, 0.63, 1.51633),
        (-9.387, 0.02, None),
        (2.578, 0.41, 1.63854),
        (21.693, d5, None),  # 5
        (-18.98, 0.11, 1.6968),
        (1.118, 0.25, None),
        (-1.467, 0.09, 1.49831),
        (1.467, 0.19, 1.84666),
        (5.221, d10, None),  # 10
        (0.0, d11, None),
        (7.47, 0.18, 1.65844),
        (-3.255, d13, None),
        (1.437, 0.31, 1.65844),
        (-5.882, 0.03, None),  # 15
        (-2.948, 0.11, 1.7552),
        (3.417, 0.72, None),
        (7.464, 0.11, 1.80518),
        (1.629, 0.09, None),
        (3.466, 0.3, 1.60311),  # 20
        (-2.293, 0.02, None),
        (1.55, 0.33, 1.6968),
        (-22.108, 0.22, None),
        (0.0, 0.59, 1.51633),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
