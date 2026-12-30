"""Zoom lens, 15 elements, 36.1 to 102 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d28
    1: (1.32, 27.38, 4.95, 38.330119),
    2: (16.57, 12.13, 4.65, 47.332123),
    3: (25.29, 3.4, 4.7, 48.282027),
}


def rows(d5, d13, d19, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (99.34, 2.8, 1.80518),  # 1
        (44.722, 9.1, 1.6968),
        (320.498, 0.1, None),
        (60.691, 5.3, 1.757),
        (273.8, d5, None),  # 5
        (626.88, 1.7, 1.83481),
        (25.5, 3.15, None),
        (66.838, 1.5, 1.7725),
        (22.065, 5.15, None),
        (-43.35, 1.3, 1.6968),  # 10
        (685.0, 0.1, None),
        (42.9, 3.3, 1.80518),
        (-110.5, d13, None),
        (30.186, 3.25, 1.8061),
        (145.0, 0.1, None),  # 15
        (26.325, 3.4, 1.6968),
        (119.28, 2.3, None),
        (-73.4, 1.35, 1.80518),
        (57.377, d19, None),
        (66.3, 1.25, 1.834),  # 20
        (17.35, 6.0, 1.48749),
        (-51.024, 3.4, None),
        (-398.5, 4.0, 1.65128),
        (-23.725, 4.46, None),
        (-17.35, 1.7, 1.834),  # 25
        (-77.48, 0.1, None),
        (60.691, 3.55, 1.65844),
        (-180.812, d28, None),  # 28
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
