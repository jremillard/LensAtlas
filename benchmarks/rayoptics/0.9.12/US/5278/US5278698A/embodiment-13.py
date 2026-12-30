"""Zoom projection lens, 7 elements, 80 to 120 mm, f/5.6 to 6.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (95.945, 170.114042),
    2: (68.224, 193.04868),
    3: (49.672, 216.054007),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-175.336, 3.0, 1.65844),  # 1
        (106.877, 30.467, None),
        (-113.052, 3.0, 1.65844),
        (118.765, 7.0, None),
        (163.406, 4.899, 1.64769),  # 5
        (-115.18, d6, None),
        (114.441, 4.757, 1.51633),
        (-304.968, 0.0, None),
        (45.72, 5.335, 1.62004),
        (126.738, 9.623, None),  # 10
        (286.061, 2.5, 1.80518),
        (42.878, 11.25, None),
        (104.511, 6.6, 1.48749),
        (-140.254, d14, None),  # 14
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
