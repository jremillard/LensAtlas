"""Petzval lens, f/3.5, corrected for four or five colors. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 0.03  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.342, 0.031, 1.53019),  # 1
    (-0.497, 0.006, None),
    (-1.19, 0.02, 1.65426),
    (1.465, 0.015, None),
    (-0.299, 0.02, 1.65426),  # 5
    (0.522, 0.001, None),
    (0.35, 0.028, 1.53019),
    (-0.438, 0.274, None),
    (0.508, 0.023, 1.53019),
    (-0.593, 0.016, None),  # 10
    (-0.225, 0.018, 1.65426),
    (1.483, 0.014, None),
    (0.417, 0.025, 1.53019),
    (-0.356, 0.268, None),
    (-0.241, 0.013, 1.65426),  # 15
    (2.412, 0.02615119, None),  # 16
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
