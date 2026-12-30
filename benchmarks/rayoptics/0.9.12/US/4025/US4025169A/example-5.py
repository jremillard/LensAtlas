"""Camera lens, 11 elements, 1 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.25586, 0.139391, 1.62299),  # 1
    (1.69156, 0.412113, None),
    (5.78979, 0.343428, 1.6425),
    (-5.87383, 0.460597, None),
    (1.99604, 0.056565, 1.744),  # 5
    (0.80039, 0.569686, None),
    (-1.25941, 0.428275, 1.62004),
    (-1.9255, 0.149492, None),
    (3.78696, 0.175754, 1.6425),
    (117.1978, 0.218178, None),  # 10
    (1.70381, 0.298984, 1.7847),
    (-9.44427, 0.391104, None),
    (-4.56597, 0.076766, 1.80518),
    (1.47541, 0.183835, None),
    (-8.41722, 0.064645, 1.7847),  # 15
    (1.16357, 0.410093, 1.713),
    (-2.47696, 0.00404, None),
    (3.84187, 0.191916, 1.6425),
    (-3.95403, 0.00404, None),
    (1.96752, 0.212117, 1.56384),  # 20
    (-7.94652, 1.59591, None),  # 21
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
