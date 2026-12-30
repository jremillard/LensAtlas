"""Lens of an electronic camera with a finder branch, 4.23 mm, f/2.5, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.21  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (21.083, 2.05, 1.80518),  # 1
    (-300.0, 0.1, None),
    (11.634, 1.0, 1.804),
    (5.249, 2.29, None),
    (-10.075, 0.8, 1.7725),  # 5
    (-496.238, 10.45, None),
    (5.637, 1.2, 1.72342),
    (25.0, 0.3, None),
    (-9.26, 0.8, 1.69895),
    (7.04, 0.64, None),  # 10
    (-57.15, 1.1, 1.6516),
    (-8.873, 0.1, None),
    (11.525, 1.8, 1.58913),
    (-9.471, 0.8, None),
    (0.0, 5.8, 1.51633),  # 15
    (0.0, 0.8, None),
    (11.891, 2.0, 1.7725),
    (-11.891, 0.11, None),
    (-9.471, 0.8, 1.84666),
    (-165.0, 0.4, None),  # 20
    (0.0, 1.2, 1.51633),
    (0.0, 1.37, 1.49782),
    (0.0, 0.1, None),
    (0.0, 0.75, 1.51633),
    (0.0, 1.19, None),  # 25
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
