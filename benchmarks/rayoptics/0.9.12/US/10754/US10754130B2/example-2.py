"""Zoom lens, 14 elements, 1 to 32.912 mm, f/3.5 to 7.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d24, d28
    1: (0.15757, 6.00017, 0.33848, 2.23541, 0.181447),
    2: (5.17089, 1.70681, 3.21853, 1.60096, 0.181444),
    3: (9.19724, 0.38458, 3.12792, 3.2699, 0.181446),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -0.0121411, -0.00311751),
    13: (0.0, -0.0122432, -0.000731472),
    15: (-0.2902, -0.00958411, 0.0),
    16: (0.0, 0.0201896, -0.00197926),
    25: (2.2882, -0.0065382, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (17.30731, 0.21445, 1.85026),  # 1
        (8.20516, 0.81264, 1.497),
        (-54.40637, 0.02257, None),
        (8.16855, 0.59819, 1.603),
        (59.30568, d5, None),  # 5
        (16.23347, 0.11287, 1.83481),
        (1.53193, 0.80587, None),
        (-2.81111, 0.11287, 1.83481),
        (20.5414, 0.02257, None),
        (4.42377, 0.48533, 1.92286),  # 10
        (-4.48371, 0.11287, None),
        (-2.90243, 0.11287, 1.7433),
        (-60.00784, d13, None),
        (0.0, 0.15801, None),
        (1.50262, 0.56433, 1.61881),  # 15
        (-6.7184, 0.02257, None),
        (3.52986, 0.38375, 1.497),
        (-6.42953, 0.09029, 1.881),
        (1.33738, 0.09932, None),
        (1.94854, 0.42889, 1.497),  # 20
        (-3.57352, d21, None),
        (3.0964, 0.32731, 1.7552),
        (-27.06478, 0.09029, 1.834),
        (1.75812, d24, None),
        (2.44724, 0.47404, 1.5311),  # 25
        (45.14673, 0.13544, None),
        (0.0, 0.1761, 1.5168),
        (0.0, d28, None),  # 28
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
