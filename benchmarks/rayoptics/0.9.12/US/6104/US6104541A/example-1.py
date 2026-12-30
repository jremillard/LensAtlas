"""Collimator for a laser scanner, 15.7 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (18.45, 3.32, 1.717),  # 1
    (-109.3, 1.18, None),
    (-15.99, 5.0, 1.78472),
    (25.95, 5.0, 1.713),
    (-18.16, 2.83, None),  # 5
    (13.46, 3.89, 1.713),
    (-88.94, 3.05, None),
    (-18.07, 3.91, 1.78472),
    (0.0, 3.437407, None),  # 9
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
