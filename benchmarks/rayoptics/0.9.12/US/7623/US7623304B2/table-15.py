"""Projection lens, 12 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (31.028, 1.2, 1.8061),  # 1
    (14.566, 5.64, None),
    (-248.6, 3.32, 1.8061),
    (-38.489, 0.2, None),
    (-619.883, 1.2, 1.8042),  # 5
    (15.843, 9.29, None),
    (-229.466, 6.74, 1.7725),
    (-35.892, 2.32, None),
    (-19.182, 3.52, 1.48749),
    (-15.943, 11.11, None),  # 10
    (43.293, 2.69, 1.84666),
    (160.741, 11.51, None),
    (-46.738, 2.22, 1.7995),
    (18.13, 15.57, 1.5168),
    (-46.308, 0.2, None),  # 15
    (35.948, 5.73, 1.48749),
    (-34.057, 0.2, None),
    (35.469, 1.2, 1.84666),
    (19.681, 1.29, None),
    (28.365, 4.54, 1.48749),  # 20
    (-153.336, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6283581, None),  # 25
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
