"""Zoom lens, 10 elements, 4.95 to 10.99 mm, f/1.59 to 1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d21
    1: (19.5, 1.76, 4.72),
    2: (8.15, 4.57, 4.72),
    3: (2.87, 7.47, 4.72),
}


def rows(d4, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (86.13, 1.0, 1.76056),  # 1
        (17.07, 3.55, None),
        (-92.54, 1.0, 1.71196),
        (22.89, d4, None),
        (36.7, 2.38, 1.81823),  # 5
        (-20.2, 1.36, None),
        (-10.86, 2.97, 1.81058),
        (29.8, 1.43, None),
        (74.0, 3.77, 1.80131),
        (-12.58, 0.1, None),  # 10
        (13.28, 2.92, 1.80505),
        (35.67, d12, None),
        (0.0, 2.06, None),
        (-16.25, 2.51, 1.76572),
        (10.98, 1.57, None),  # 15
        (21.98, 2.75, 1.62906),
        (-11.9, 0.2, None),
        (14.35, 2.64, 1.50005),
        (-166.04, 0.0, None),
        (0.0, 5.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
