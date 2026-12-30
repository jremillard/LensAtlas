"""Projection lens, 14 elements, 15.6 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (49.868, 2.72, 1.6968),  # 1
    (144.658, 0.2, None),
    (36.327, 1.2, 1.84666),
    (14.203, 4.05, None),
    (102.552, 1.2, 1.62041),  # 5
    (14.652, 10.68, None),
    (194.062, 2.5, 1.7725),
    (33.926, 2.66, None),
    (-191.41, 4.5, 1.80518),
    (-26.231, 0.2, None),  # 10
    (167.941, 3.5, 1.80518),
    (-748.76, 3.78, None),
    (-24.088, 4.6, 1.48749),
    (-17.558, 17.43, None),
    (-183.652, 3.49, 1.48749),  # 15
    (-20.557, 2.49, None),
    (-17.212, 2.07, 1.697),
    (21.513, 6.67, 1.48749),
    (-33.387, 0.48, None),
    (40.968, 6.7, 1.497),  # 20
    (-25.427, 0.2, None),
    (44.282, 1.2, 1.834),
    (16.377, 5.97, 1.48749),
    (80.263, 34.0, None),
    (35.0, 20.0, 1.6968),  # 25
    (0.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6062901, None),  # 28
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
