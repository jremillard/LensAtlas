"""Projection lens, 14 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (52.751, 3.18, 1.48749),  # 1
    (0.0, 0.2, None),
    (33.043, 1.24, 1.8042),
    (13.647, 4.05, None),
    (95.922, 1.2, 1.8042),  # 5
    (16.42, 3.6, None),
    (-85.483, 1.2, 1.8042),
    (62.591, 4.61, 1.6398),
    (-19.695, 2.43, None),
    (-16.204, 2.77, 1.713),  # 10
    (-22.105, 6.45, None),
    (-21.019, 5.9, 1.7495),
    (-19.087, 31.21, None),
    (-42.812, 5.2, 1.48749),
    (-23.589, 0.2, None),  # 15
    (78.117, 5.8, 1.48749),
    (-20.355, 1.4, 1.7859),
    (0.0, 0.2, None),
    (32.412, 4.68, 1.5168),
    (-58.965, 2.62, None),  # 20
    (78.293, 3.0, 1.8042),
    (16.655, 5.48, 1.5176),
    (0.0, 34.0, None),
    (35.0, 20.0, 1.5168),
    (0.0, 0.66, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6257924, None),  # 27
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
