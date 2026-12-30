"""Zoom lens, 29 elements, 13.74 to 1374.4 mm, f/3.69 to 12.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.69  # no value depends on it

POSITIONS = {  # d9, d19, d28
    1: (1.41, 170.98, 3.05),
    2: (78.67, 71.53, 25.25),
    3: (98.1, 1.03, 76.32),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    12: (0.0, 0.0, 4.7790123e-07, -1.3812512e-07, 2.4678936e-09, 3.1603311e-09, -1.8070625e-10, -2.9300333e-11, 2.1108302e-12, 1.4458394e-13, -1.1349408e-14, -4.1179648e-16, 3.3081291e-17, 6.8049537e-19, -5.3975132e-20, -6.066129e-22, 4.6423896e-23, 2.2572407e-25, -1.640871e-26),
    21: (0.0, 4.1633363e-21, -8.4037455e-07, 2.6250808e-07, -1.1009805e-08, -4.2663286e-09, 4.0709855e-10, 2.7006418e-11, -3.8745172e-12, -8.1418547e-14, 1.8610257e-14, 1.0670067e-16, -5.1319122e-17, -7.1527693e-22, 8.2365617e-20, -1.3137136e-22, -7.1580543e-23, 8.9919117e-26, 2.6042989e-26),
}  # fmt: skip


def rows(d9, d19, d28):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (195.5767, 3.05, 1.51633),  # 1
        (139.5867, 14.65, 1.497),
        (-720.1754, 0.17, None),
        (171.5069, 4.66, 1.83481),
        (95.0554, 12.73, 1.43875),  # 5
        (416.5718, 9.88, None),
        (96.0628, 18.74, 1.43875),
        (-306.9249, 2.74, 1.48749),
        (289.0839, d9, None),
        (208.4668, 1.76, 1.7725),  # 10
        (61.7521, 13.11, None),
        (152.4701, 3.69, 1.7432),
        (82.0306, 5.91, None),
        (391.4734, 1.24, 1.72916),
        (19.1486, 5.5, 1.80518),  # 15
        (44.7289, 2.48, None),
        (-50.196, 2.66, 1.80518),
        (-20.554, 1.27, 1.804),
        (102.5169, d19, None),
        (78.5397, 4.51, 1.497),  # 20
        (-88.9792, 0.25, None),
        (86.0332, 2.25, 1.95375),
        (40.229, 5.14, 1.43875),
        (-180.3181, 0.49, None),
        (77.8421, 2.49, 1.43875),  # 25
        (-5712.2468, 0.16, None),
        (69.1743, 4.82, 1.51633),
        (116.4111, d28, None),
        (0.0, 0.95, None),
        (95.7319, 1.47, 1.816),  # 30
        (20.1185, 7.88, 1.51742),
        (-20.8734, 1.71, 1.51633),
        (8768.0559, 4.33, None),
        (-138.9571, 0.85, 1.48749),
        (43.7015, 0.12, None),  # 35
        (17.6892, 2.9, 1.62588),
        (1652.3241, 0.5, None),
        (-65.4585, 0.85, 1.83481),
        (29.2849, 30.76, None),
        (33.0265, 2.49, 1.6398),  # 40
        (-43.1444, 0.12, None),
        (28.429, 2.82, 1.497),
        (-33.0668, 1.35, 1.72916),
        (34.7155, 0.6, None),
        (74.8704, 1.94, 1.804),  # 45
        (46.4096, 3.97, None),
        (0.0, 1.0, 1.5168),
        (0.0, 4.13, None),
        (152.0966, 1.46, 1.8919),
        (11.3501, 7.56, 1.497),  # 50
        (-22.286, 5.0, None),
        (0.0, 1.0, 1.51633),
        (0.0, 22.29, None),  # 53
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 51, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[50:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 51, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[50:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 51, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[50:-1])
print(json.dumps(out))
