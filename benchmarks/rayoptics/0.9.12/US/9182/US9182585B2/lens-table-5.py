"""Endoscope objective, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2516, 1.883),  # 1
    (0.7628, 0.6775, None),
    (0.0, 0.0841, None),
    (-4.322, 0.3485, 1.883),
    (-2.3317, 0.2914, None),  # 5
    (-1.529, 0.4841, 1.883),
    (-1.341, 0.2509, None),
    (-14.1643, 0.3607, 1.883),
    (-17.2905, 0.1895, None),
    (0.0, 0.5222, None),  # 10
    (2.1889, 0.6225, 1.51823),
    (-4.1376, 0.3633, None),
    (5.2905, 1.0154, 1.48749),
    (-1.1207, 0.3145, 1.92286),
    (-2.9312, 0.0629, None),  # 15
    (0.0, 0.3899, 1.514),
    (0.0, 0.0377, None),
    (0.0, 0.3899, 1.523),
    (0.0, 0.506, None),
    (0.0, 0.6289, 1.51633),  # 20
    (0.0, 0.0126, 1.513),
    (0.0, 0.3773, 1.506),  # 22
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
