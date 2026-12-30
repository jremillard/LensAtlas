"""Camera lens, 12 elements, 24.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (68.243, 3.88, 1.62),  # 1
    (252.73, 0.15, None),
    (41.127, 1.0, 1.885),
    (15.87, 7.54, None),
    (17.325, 2.68, 1.85),  # 5
    (23.812, 4.21, None),
    (24.185, 0.9, 1.8567),
    (11.353, 2.28, None),
    (40.705, 2.5, 1.8524),
    (-104.354, 0.15, None),  # 10
    (-198.801, 4.5, 1.5153),
    (30.45, 4.68, None),
    (0.0, 0.15, None),
    (33.576, 5.36, 1.7891),
    (-19.804, 2.82, None),  # 15
    (-19.673, 4.0, 1.85),
    (31.003, 0.6, 1.6356),
    (134.602, 0.05, 1.5425),
    (42.978, 1.11, None),
    (-69.862, 2.46, 1.487),  # 20
    (-16.976, 0.15, None),
    (2113.644, 2.82, 1.6701),
    (-25.957, 37.989112, None),  # 23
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
