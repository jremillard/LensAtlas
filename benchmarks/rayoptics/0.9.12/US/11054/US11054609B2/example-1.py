"""Eyepiece, 9 elements, 26.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (22.0, 8.0, 1.795),  # 1
    (52.8, 3.0, 1.7015),
    (15.2, 6.9, None),
    (0.0, 1.5, 1.4978),
    (52.8, 22.3, None),  # 5
    (-28.0, 2.5, 1.8052),
    (-102.0, 10.2, 1.755),
    (-30.0, 0.5, None),
    (206.5, 9.2, 1.7292),
    (-63.8, 0.5, None),  # 10
    (61.5, 7.5, 1.7292),
    (-392.0, 0.5, None),
    (30.0, 12.5, 1.5932),
    (-61.5, 2.0, 1.7174),
    (35.0, 16.793578, None),  # 15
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
