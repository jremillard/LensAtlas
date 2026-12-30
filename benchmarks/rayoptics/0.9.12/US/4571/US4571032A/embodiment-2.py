"""Zoom part with a virtual image for a lens array, f = -14 to -40 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d12
    1: (1.436, 16.0, -23.71),
    2: (11.475, 8.863, -23.71),
    3: (14.487, 2.745, -23.71),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (112.031, 2.0, 1.80518),  # 1
        (37.259, 7.52, 1.58913),
        (-76.41, 0.12, None),
        (25.085, 4.51, 1.62299),
        (67.808, d5, None),  # 5
        (-953.365, 0.9, 1.58913),
        (11.473, 3.24, None),
        (-19.418, 0.72, 1.58913),
        (14.172, 2.69, 1.80518),
        (72.777, d10, None),  # 10
        (-29.991, 1.0, 1.51633),
        (1318.117, d12, None),  # 12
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
