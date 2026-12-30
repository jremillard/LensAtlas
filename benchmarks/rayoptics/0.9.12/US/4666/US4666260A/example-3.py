"""Telephoto lens, 10 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d19
    1: (1e10, 10.17, 7.41, 79.538834),
    2: (301.8, 12.5, 59.15, 75.703601),
}


def rows(d8, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (94.721, 5.0, 1.48749),  # 1
        (272.535, 0.5, None),
        (55.467, 9.73, 1.497),
        (-2363.353, 0.5, None),
        (42.491, 7.07, 1.497),  # 5
        (94.39, 2.96, None),
        (180.755, 2.8, 1.6134),
        (30.633, d8, None),
        (-60.559, 2.5, 1.63636),
        (-401.868, 3.71, 1.6968),  # 10
        (-89.719, 0.2, None),
        (141.85, 3.8, 1.7725),
        (-428.544, d13, None),
        (-207.666, 2.79, 1.80518),
        (-69.894, 0.1, None),  # 15
        (-83.678, 5.5, 1.7725),
        (52.083, 39.67, None),
        (87.211, 5.0, 1.51633),
        (-285.41, d19, None),  # 19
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
