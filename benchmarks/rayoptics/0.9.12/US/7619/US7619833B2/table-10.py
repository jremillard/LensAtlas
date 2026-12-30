"""Projection lens, 14 elements, 16 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (58.661, 2.75, 1.72342),  # 1
    (296.068, 0.2, None),
    (38.678, 1.2, 1.84666),
    (12.051, 5.09, None),
    (1635.078, 1.2, 1.7725),  # 5
    (26.158, 9.6, None),
    (-431.762, 1.79, 1.7725),
    (39.186, 2.51, None),
    (-900.519, 3.72, 1.80518),
    (-28.864, 1.98, None),  # 10
    (96.704, 3.11, 1.56883),
    (-142.199, 3.11, None),
    (-29.783, 3.56, 1.48749),
    (-19.289, 22.44, None),
    (-187.062, 3.37, 1.48749),  # 15
    (-23.585, 2.83, None),
    (-19.399, 1.2, 1.697),
    (20.275, 5.86, 1.48749),
    (-32.409, 4.37, None),
    (42.016, 6.03, 1.497),  # 20
    (-27.058, 0.2, None),
    (42.061, 1.2, 1.834),
    (15.654, 6.98, 1.48749),
    (-1138.053, 34.0, None),
    (-100.0, 3.0, 1.7725),  # 25
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.622714, None),  # 28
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
