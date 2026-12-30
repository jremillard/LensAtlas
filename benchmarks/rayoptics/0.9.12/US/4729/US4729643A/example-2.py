"""Zoom lens, 13 elements, 77.25 to 193 mm, f/3.6 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d22
    1: (3.924, 23.305, 43.272),
    2: (22.021, 12.415, 47.161),
    3: (26.117, 3.361, 63.216),
}


def rows(d5, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (45.802, 4.6, 1.51742),  # 1
        (130.896, 0.3, None),
        (78.152, 1.0, 1.80518),
        (43.134, 5.8, 1.5168),
        (457.905, d5, None),  # 5
        (-96.922, 1.0, 1.6968),
        (25.5, 4.1, 1.80518),
        (76.588, 3.5, None),
        (-54.646, 1.0, 1.60311),
        (79.923, d10, None),  # 10
        (-249.862, 3.6, 1.48749),
        (-36.934, 0.3, None),
        (35.257, 6.8, 1.48749),
        (-49.715, 1.0, 1.80518),
        (-1681.074, 0.3, None),  # 15
        (38.821, 3.0, 1.48749),
        (104.753, 18.5, None),
        (89.722, 5.0, 1.51454),
        (-47.73, 6.0, None),
        (-26.0, 1.0, 1.7859),  # 20
        (23.028, 3.0, 1.72825),
        (-807.706, d22, None),  # 22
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
