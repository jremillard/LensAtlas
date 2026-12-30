"""Projection lens, 14 elements, 16 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (44.518, 3.19, 1.6968),  # 1
    (189.427, 0.2, None),
    (37.132, 1.2, 1.84666),
    (11.533, 5.27, None),
    (-1723.046, 1.2, 1.62041),  # 5
    (22.704, 7.72, None),
    (-501.372, 2.5, 1.7725),
    (42.947, 2.08, None),
    (-767.721, 4.5, 1.80518),
    (-29.817, 0.2, None),  # 10
    (716.065, 3.5, 1.80518),
    (-106.607, 4.31, None),
    (-24.629, 3.54, 1.48749),
    (-17.829, 21.15, None),
    (447.567, 3.73, 1.48749),  # 15
    (-22.012, 1.62, None),
    (-19.72, 1.2, 1.697),
    (20.264, 7.0, 1.48749),
    (-35.256, 4.0, None),
    (40.071, 5.92, 1.497),  # 20
    (-29.004, 0.2, None),
    (41.457, 1.2, 1.834),
    (15.587, 6.85, 1.48749),
    (816.987, 34.0, None),
    (-100.0, 3.0, 1.7725),  # 25
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6236837, None),  # 28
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
