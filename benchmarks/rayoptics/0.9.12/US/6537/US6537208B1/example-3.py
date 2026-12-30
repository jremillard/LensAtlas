"""Magnifying endoscope objective with moving image sensor, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.053  # no value depends on it

POSITIONS = {  # object distance, d10, d15
    1: (7.326, 0.2031, -0.007060263),
    2: (0.814, 1.3757, -0.02359029),
}


def rows(d10, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.1534, 1.57135),  # 1
        (0.3578, 0.1678, None),
        (1.8555, 0.4111, 1.80518),
        (0.0, 0.0163, None),
        (0.0, 0.5081, 1.48749),  # 5
        (-0.5889, 0.1217, None),
        (0.0, 0.5332, 1.53996),
        (-0.5918, 0.1775, 1.80518),
        (-1.1384, 0.0, None),
        (0.0, d10, None),  # 10
        (0.0, 0.01, None),
        (0.0, 2.0, 1.51633),
        (0.0, 0.5672, 1.51633),
        (0.0, 0.0, None),
        (0.0, d15, None),  # 15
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
