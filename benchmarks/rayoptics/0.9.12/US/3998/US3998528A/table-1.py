"""Ultrafiche reader lens, 7 mm F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.34  # no value depends on it
DISTANCE = 1135.967  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (115.6208, 2.286, 1.785),  # 1
    (-301.752, 12.8016, None),
    (19.1008, 1.27, 1.691),
    (8.9154, 34.4678, None),
    (67.93992, 4.064, 1.734),  # 5
    (-13.4112, 0.70866, None),
    (-11.7348, 1.016, 1.805),
    (-39.5986, 0.127, None),
    (18.1229, 6.8834, 1.734),
    (-35.6108, 0.127, None),  # 10
    (9.6012, 2.54, 1.734),
    (85.29066, 0.0508, None),
    (195.6308, 4.7498, 1.805),
    (7.366, 1.3716, None),
    (0.0, 3.1496, 1.52),  # 15
    (0.0, 0.04046984, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["enlargement"] = magnification(lens)
print(json.dumps(out))
