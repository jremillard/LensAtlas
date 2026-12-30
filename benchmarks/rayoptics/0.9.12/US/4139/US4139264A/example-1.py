"""Compact telephoto lens, f = 100 mm, F/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (29.87, 3.53, 1.51633),  # 1
    (215.57, 4.2, None),
    (-195.99, 1.03, 1.76182),
    (90.38, 0.05, None),
    (28.32, 3.27, 1.51633),  # 5
    (76.39, 16.58, None),
    (20.96, 1.75, 1.51874),
    (26.26, 14.8, None),
    (-13.39, 1.0, 1.762),
    (308.99, 2.06, 1.80518),  # 10
    (-26.98, 30.05912, None),  # 11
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
out["front_1_to_3"] = None  # this program cannot calculate it
out["front_1_to_4"] = None  # this program cannot calculate it
print(json.dumps(out))
