"""Projection zoom lens, 15 elements, 1 to 1.33 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d13, d16, d19, d26, d31
    1: (0.237, 1.669, 0.805, 0.012, -0.0008203701),
    2: (0.569, 1.187, 0.819, 0.147, -0.003548793),
    3: (1.131, 0.271, 0.852, 0.468, -0.01106882),
}


def rows(d13, d16, d19, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (3.45, 0.616, 1.804),  # 1
        (9.314, 0.01, None),
        (2.58, 0.132, 1.7292),
        (1.487, 0.55, None),
        (6.811, 0.108, 1.804),  # 5
        (1.466, 0.638, None),
        (-2.353, 0.089, 1.744),
        (3.241, 0.36, None),
        (5.388, 0.11, 1.8052),
        (2.266, 0.779, 1.788),  # 10
        (-2.556, 0.008, None),
        (2.837, 0.284, 1.5174),
        (25.096, d13, None),
        (7.725, 0.326, 1.6398),
        (-2.661, 0.077, 1.804),  # 15
        (3.812, d16, None),
        (0.0, 0.193, None),
        (2.37, 0.144, 1.744),
        (-10.107, d19, None),
        (1.475, 0.054, 1.6727),  # 20
        (1.144, 0.276, None),
        (-1.046, 0.062, 1.7283),
        (3.209, 0.34, 1.497),
        (-1.499, 0.008, None),
        (8.852, 0.335, 1.497),  # 25
        (-1.832, d26, None),
        (2.726, 0.299, 1.744),
        (-12.055, 0.761, None),
        (0.0, 1.212, 1.5163),
        (0.0, 0.116, 1.4875),  # 30
        (0.0, d31, None),  # 31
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
