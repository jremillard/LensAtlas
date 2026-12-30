"""Wide projection zoom with an intermediate image, 4.13 to 4.42 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 43
EPD = 0.21  # no value depends on it
DISTANCE = 900.0  # of the object

POSITIONS = {  # d32, d38, d47, d49, d58
    1: (61.5627, 2.1187, 4.2751, 2.0, 0.01752),
    2: (54.4809, 9.2006, 3.4179, 2.8572, 0.02418),
    3: (48.8203, 14.8611, 2.6525, 3.6226, 0.02559),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 7.49149e-07, -8.14968e-08, 2.48225e-11, 0.0),
    8: (-0.780983, -7.67498e-06, -1.35416e-07, -6.9981e-10, 2.49483e-12),
    19: (0.0, 3.04154e-06, -7.32504e-08, -1.34292e-11, 5.48971e-13),
    20: (0.0, 2.15586e-05, -5.38942e-09, -1.00368e-10, 4.46874e-13),
    29: (0.0, 7.02934e-05, -1.77729e-07, 1.07323e-10, 0.0),
    30: (0.0, 4.63496e-06, -1.09151e-07, 2.42157e-11, 0.0),
}  # fmt: skip


def rows(d32, d38, d47, d49, d58):
    """Surfaces 1 to 58: radius (0 is flat), thickness, index."""
    return [
        (77.3568, 4.5, 1.90366),  # 1
        (45.35, 15.3762, None),
        (117.221, 6.641, 1.72342),
        (357.2767, 1.2, None),
        (72.8225, 2.5, 1.8042),  # 5
        (20.9717, 3.6489, None),
        (22.784, 3.2, 1.80835),
        (11.3245, 7.7793, None),
        (25.8208, 5.2331, 1.8061),
        (247.6412, 1.2953, None),  # 10
        (-88.7021, 16.9268, 1.618),
        (-44.7414, 0.2667, None),
        (39.0052, 5.8274, 1.497),
        (-37.0157, 1.8308, None),
        (-22.3393, 1.0, 1.86966),  # 15
        (111.7046, 0.5502, None),
        (241.8892, 8.9668, 1.497),
        (-20.3103, 0.2, None),
        (-38.7893, 6.1008, 1.68948),
        (-22.7469, 4.5383, None),  # 20
        (57.3546, 12.7464, 1.497),
        (-107.1055, 0.2, None),
        (105.1674, 6.6762, 1.92286),
        (-415.6809, 0.2, None),
        (28.4096, 8.4973, 1.92286),  # 25
        (47.0932, 13.9794, None),
        (-53.0905, 3.501, 1.80809),
        (35.1589, 4.3239, None),
        (800.0, 3.0, 1.68948),
        (21.5367, 32.9326, None),  # 30
        (-115.8955, 12.4615, 1.83481),
        (-41.251, d32, None),
        (163.3333, 6.0569, 1.8061),
        (-239.3677, 45.7401, None),
        (-39.7464, 1.5, 1.738),  # 35
        (73.1544, 2.8822, None),
        (91.1625, 7.5934, 1.55032),
        (-34.2444, d38, None),
        (26.1637, 5.064, 1.5927),
        (59.3635, 0.2, None),  # 40
        (27.0031, 1.5, 1.56883),
        (18.7712, 6.3264, None),
        (0.0, 23.3018, None),
        (-26.5239, 1.0, 1.738),
        (123.7291, 0.2, None),  # 45
        (99.8904, 5.7887, 1.437),
        (-31.2932, d47, None),
        (46.7343, 7.5633, 1.497),
        (-58.8101, d49, None),
        (33.9425, 1.5, 1.738),  # 50
        (23.4039, 7.0402, None),
        (30.4223, 7.9862, 1.437),
        (-136.3758, 12.7, None),
        (0.0, 25.0, 1.58913),
        (0.0, 1.0, None),  # 55
        (0.0, 3.0, 1.50847),
        (0.0, 1.0, None),
        (0.0, d58, None),  # 58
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
