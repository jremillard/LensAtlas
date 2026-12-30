"""Projection lens, 10 elements, 70 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (79.787, 2.4, 1.761818),  # 1
    (54.557, 17.723, None),
    (59.224, 14.33, 1.846663),
    (371.522, 0.1, None),
    (44.512, 8.415, 1.846663),  # 5
    (23.994, 13.423, None),
    (36756.0, 20.0, 1.487489),
    (36.944, 17.695, None),
    (144.342, 11.192, 1.804199),
    (-42.186, 0.1, None),  # 10
    (-58.948, 3.549, 1.58143),
    (528.605, 2.792, None),
    (0.0, 13.098, None),
    (-55.313, 8.041, 1.846663),
    (88.711, 10.637, 1.658435),  # 15
    (-54.793, 0.1, None),
    (453.429, 6.406, 1.804199),
    (-104.659, 85.154, None),
    (90.991, 7.776, 1.804199),
    (445.776, 41.494137, None),  # 20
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
