"""Telephoto lens, 16 elements, 588 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (285.176, 12.69, 1.59349),  # 1
    (-4767.657, 161.04, None),
    (122.017, 15.58, 1.43387),
    (-233.175, 0.0, None),
    (-238.384, 1.6, 1.8061),  # 5
    (141.021, 0.15, None),
    (93.182, 10.34, 1.43387),
    (377.979, 45.03, None),
    (80.811, 5.76, 1.84666),
    (182.524, 0.15, None),  # 10
    (120.397, 2.0, 1.8042),
    (44.703, 13.45, 1.437),
    (642.625, 15.35, None),
    (0.0, 3.49, None),
    (491.75, 1.6, 1.59349),  # 15
    (62.367, 38.06, None),
    (325.083, 1.5, 1.89286),
    (59.275, 4.64, 1.738),
    (-214.466, 1.0, None),
    (74.22, 4.0, 1.80518),  # 20
    (-119.987, 1.3, 1.59349),
    (41.29, 4.13, None),
    (-102.097, 1.3, 1.816),
    (85.886, 3.79, None),
    (68.86, 5.13, 1.85478),  # 25
    (2687.062, 30.08, None),
    (99.601, 9.53, 1.66565),
    (-56.296, 1.5, 1.89286),
    (979.304, 5.25, None),
    (0.0, 2.2, 1.51633),  # 30
    (0.0, 73.9, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
