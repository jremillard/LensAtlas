"""Projection zoom lens with an image inside, 20 elements, 4.19 to 4.4 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d12, d22, d25, d34, d38
    1: (15.09, 15.11, 15.32, 1.01, 0.00198809),
    2: (14.49, 13.27, 16.34, 2.43, 0.001983512),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-2.281535577, 0.00523578863, -9.609454642e-05, -3.417342323e-05, 2.393103761e-06, 2.356160645e-08, -7.704930337e-09, 1.524250488e-10, 1.152728344e-11, -4.628723471e-13, -7.544417262e-15, 5.946627691e-16, -4.388916522e-19, -4.048519425e-19, 3.654802831e-21, 1.427640048e-22, -2.002803443e-24, -2.053537167e-26, 3.588019308e-28),
    2: (-2.779455754, 0.004829025389, -0.0002050901737, 0.0001498597667, -4.121200708e-05, 5.725633343e-06, -5.439127275e-07, 4.031149971e-08, -2.351866483e-09, 1.005998594e-10, -2.874709467e-12, 5.077724555e-14, -6.570523507e-16, 1.341568597e-17, -1.982908001e-19, -2.989329943e-21, 9.165012117e-23, 5.57055221e-25, -1.93748867e-26),
    5: (0.0, 0.0, -1.960082876e-05, 0.0, 1.166446116e-07, 0.0, -5.895583355e-11, 0.0, -2.77893e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-128.8935555, -0.0008304303596, 0.002725631966, -0.0007633170821, 2.210225222e-05, 1.793272746e-05, -2.098936733e-06, -1.757191787e-07, 3.426904198e-08, 9.354895358e-10, -2.810119554e-10, -2.76556772e-12, 1.320785397e-12, 3.916091125e-15, -3.610002363e-15, -8.190872979e-19, 5.351178262e-18, -2.546808602e-21, -3.334925057e-21),
    20: (4.435753286, 0.001253573891, -0.001092034939, 0.0004643524889, -6.371363228e-05, -1.447444636e-05, 3.901509263e-06, 1.097257886e-07, -9.837739715e-08, 3.419576172e-09, 1.24464572e-09, -8.132111342e-11, -8.234131811e-12, 7.186170331e-13, 2.531114055e-14, -2.94534039e-15, -1.322774474e-17, 4.656736614e-18, -6.607949738e-20),
    21: (0.0, 0.0, -4.44535e-06, 0.0, -2.134238525e-08, 0.0, 8.07207e-12, 0.0, 1.165780975e-14, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d22, d25, d34, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (-4.3018, 2.6651, 1.53158),  # 1
        (-6.5115, 5.1726, None),
        (54.4074, 1.7247, 1.6968),
        (15.38, 5.0295, None),
        (49.8134, 1.2421, 1.804),  # 5
        (11.4728, 10.2287, None),
        (-14.9695, 1.7357, 1.59282),
        (-29.4133, 0.9579, None),
        (-216.2969, 5.4433, 1.83481),
        (-49.5437, 1.7247, None),  # 10
        (141.3794, 8.1635, 1.90366),
        (-97.8638, d12, None),
        (42.4386, 11.3792, 1.497),
        (-38.341, 11.8726, None),
        (17.8198, 10.351, 1.59282),  # 15
        (-24.4391, 0.9317, 1.80518),
        (23.2331, 6.5323, 1.497),
        (-36.5216, 1.8, None),
        (19.9504, 3.1375, 1.491),
        (26.4419, 27.4815, None),  # 20
        (-41.0636, 7.3389, 1.834),
        (-21.7501, d22, None),
        (65.7787, 8.5029, 1.83481),
        (-27.8165, 1.449, 1.84666),
        (-70.8402, d25, None),  # 25
        (43.8585, 1.0346, 1.89286),
        (16.3002, 1.2182, None),
        (29.0314, 2.8237, 1.90366),
        (-128.8598, 8.9215, None),
        (-26.6875, 0.6903, 1.84666),  # 30
        (21.6047, 13.1872, 1.59282),
        (-64.7987, 2.0672, None),
        (174.4992, 5.6141, 1.497),
        (-22.8012, d34, None),
        (81.491, 2.725, 1.89286),  # 35
        (-106.1259, 12.5215, None),
        (0.0, 22.2759, 1.51633),
        (0.0, d38, None),  # 38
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
