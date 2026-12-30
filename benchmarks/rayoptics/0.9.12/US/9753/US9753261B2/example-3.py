"""Projection lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.999, 0.25, 1.902),  # 1
    (67.474, 0.38, None),
    (1.963, 0.19, 1.497),
    (0.514, 1.24, None),
    (-0.679, 0.09, 1.902),  # 5
    (2.278, 0.26, 1.816),
    (-0.781, 0.02, None),
    (-4.968, 0.13, 1.882),
    (-1.575, 0.02, None),
    (3.74, 0.15, 1.8348),  # 10
    (-7.891, 1.42, None),
    (-7.194, 0.2, 1.7292),
    (-2.348, 0.02, None),
    (-21.581, 0.21, 1.882),
    (-2.583, 0.02, None),  # 15
    (0.0, 0.32, 1.5163),
    (0.0, 0.05, None),  # 17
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
