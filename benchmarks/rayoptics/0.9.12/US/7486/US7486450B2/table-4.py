"""Projection lens, 14 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.769, 3.2, 1.5168),  # 1
    (-1614.044, 0.29, None),
    (26.752, 1.66, 1.8042),
    (12.765, 3.65, None),
    (68.006, 1.2, 1.8042),  # 5
    (15.268, 3.66, None),
    (-48.194, 1.2, 1.8042),
    (34.131, 7.68, 1.69895),
    (-21.387, 1.39, None),
    (-14.551, 3.0, 1.80518),  # 10
    (-23.922, 1.63, None),
    (-45.447, 4.89, 1.702),
    (-21.75, 27.56, None),
    (-232.786, 5.2, 1.5176),
    (-27.179, 1.76, None),  # 15
    (131.09, 5.03, 1.48749),
    (-19.074, 6.04, 1.8045),
    (65.793, 0.51, None),
    (41.955, 6.71, 1.6223),
    (-35.659, 0.54, None),  # 20
    (41.197, 1.4, 1.8042),
    (16.305, 6.14, 1.5168),
    (-319.835, 34.0, None),
    (-100.0, 3.0, 1.76182),
    (-44.0, 0.66, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6495863, None),  # 27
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
