"""Collimator for a laser scanner, 15.7 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (14.17, 3.37, 1.717),  # 1
    (93.56, 2.01, None),
    (-22.08, 5.0, 1.78472),
    (15.1, 5.0, 1.713),
    (-29.59, 2.22, None),  # 5
    (10.41, 4.58, 1.713),
    (-39.3, 1.87, None),
    (-12.41, 3.2, 1.78472),
    (0.0, 3.184435, None),  # 9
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
out["ratio_5"] = None  # this program cannot calculate it
print(json.dumps(out))
