"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d7, d9, d17
    1: (0.711, 1.176, 0.124, -0.01186361),
    2: (0.629, 1.122, 0.26, -0.01271969),
    3: (0.581, 1.082, 0.348, -0.01355771),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-90.88598, -0.118349, 1.71296, -2.00829, 0.698547, -0.0373854, 1.1894, -0.909984, 0.969712, -4.88947, 3.39789, 14.322, -39.8717, 44.4632, -18.8329),
    2: (-90.99999, -0.0688213, 1.57152, 0.574892, -6.2552, 6.22429, 4.03135, -2.3849, -6.79893, 5.49542, -32.6548, 33.6707, -17.7006, 143.818, -152.125),
    8: (0.0, 0.0, -0.198764, 0.0, -1.12305, 0.0, 3.44772, 0.0, -15.3139, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -0.0853616, 0.0, -0.636565, 0.0, 1.06612, 0.0, -5.5569, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d7, d9, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-10.598, 0.178, 1.491),  # 1
        (3.63, 0.359, None),
        (-2.725, 0.062, 1.4875),
        (1.022, d4, None),
        (2.851, 0.18, 1.7725),  # 5
        (-2.882, 0.314, None),
        (0.0, d7, None),
        (-3.835, 0.286, 1.5686),
        (-1.068, d9, None),
        (-1.333, 0.059, 1.7283),  # 10
        (2.287, 0.065, None),
        (14.964, 0.314, 1.5891),
        (-1.459, 0.094, None),
        (2.022, 0.37, 1.5891),
        (-2.614, 0.84, None),  # 15
        (0.0, 1.27, 1.5163),
        (0.0, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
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
