"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (24.122, 1.2, 1.84666),  # 1
    (14.045, 5.09, None),
    (87.269, 3.74, 1.6727),
    (-55.482, 0.2, None),
    (147.328, 1.2, 1.8042),  # 5
    (14.505, 3.49, None),
    (-94.574, 1.2, 1.713),
    (36.438, 6.49, None),
    (-644.843, 4.55, 1.6968),
    (-30.797, 2.74, None),  # 10
    (-16.965, 3.58, 1.48749),
    (-15.216, 0.2, None),
    (49.708, 3.24, 1.80518),
    (996.819, 23.2, None),
    (-71.67, 2.2, 1.834),  # 15
    (21.186, 4.82, 1.48749),
    (-37.944, 8.52, None),
    (37.949, 5.54, 1.5168),
    (-35.101, 0.2, None),
    (46.301, 1.2, 1.834),  # 20
    (16.657, 7.04, 1.48749),
    (-93.805, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6334067, None),  # 26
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
