"""Petzval lens, f/2, corrected for three colors. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.066, 0.094, 1.48794),  # 1
    (-1.933, 0.156, None),
    (4.568, 0.087, 1.48794),
    (-1.026, 0.004, None),
    (-0.991, 0.037, 1.6998),  # 5
    (24.483, 0.033, None),
    (-1.339, 0.037, 1.6998),
    (63.427, 0.001, None),
    (0.85, 0.087, 1.48794),
    (-5.545, 0.873, None),  # 10
    (0.422, 0.05, 1.48794),
    (-0.555, 0.01, None),
    (-0.473, 0.025, 1.6998),
    (-5.724, 0.032, None),
    (-2.021, 0.025, 1.6998),  # 15
    (0.969, 0.001, None),
    (0.34, 0.05, 1.48794),
    (-0.798, 0.249, None),
    (-0.252, 0.025, 1.6998),
    (5.189, 0.01563094, None),  # 20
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
