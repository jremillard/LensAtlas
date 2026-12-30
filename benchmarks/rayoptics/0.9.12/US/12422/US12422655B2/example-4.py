"""Wide projection zoom with an intermediate image, 7.25 to 7.77 mm, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1065.7157  # of the object

POSITIONS = {  # d30, d34, d36, d45, d47, d53
    1: (80.13, 2.4064, 2.0, 2.9859, 4.2696, 1.00464),
    2: (77.1041, 2.3383, 5.0939, 2.9042, 4.3513, 1.01668),
    3: (73.7905, 2.0, 8.7459, 2.7968, 4.4587, 1.02526),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.000123207, -2.64346e-07, -6.70631e-08, 1.82466e-09, -1.59622e-11, -6.202e-14, 2.06858e-15, -1.04117e-17),
    2: (-0.853791, 0.00016532, -4.0145e-06, 4.12521e-09, 9.64433e-11, -1.78094e-12, 3.1626e-14, 6.61916e-16, -8.92584e-18),
    9: (0.0, 0.0, -2.10717e-05, 0.0, -6.55977e-08, 0.0, -1.66719e-11, 0.0, -2.25629e-12),
    10: (0.0, 0.0, 4.9427e-06, 0.0, 4.28518e-09, 0.0, 1.37239e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d34, d36, d45, d47, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (853.3866, 10.0, 1.5094),  # 1
        (48.2164, 20.7055, None),
        (60.3303, 3.5, 1.8042),
        (35.4713, 9.1814, None),
        (59.1311, 2.5, 1.8042),  # 5
        (26.228, 21.7997, None),
        (-52.1302, 9.5634, 1.8042),
        (-50.0587, 12.8145, None),
        (-24.448, 9.6616, 1.51633),
        (-18.3832, 0.2, None),  # 10
        (-86.4089, 8.1671, 1.497),
        (-24.8167, 0.2, None),
        (-27.1597, 2.5, 1.86966),
        (547.9412, 0.5617, None),
        (16222.8188, 11.2562, 1.497),  # 15
        (-37.4097, 0.96, None),
        (-1502.0552, 13.8266, 1.497),
        (-46.3627, 51.6683, None),
        (114.8309, 13.8691, 1.92286),
        (-243.4028, 2.1747, None),  # 20
        (34.7977, 10.678, 1.92286),
        (46.8551, 8.21, None),
        (161.9241, 2.9192, 1.8042),
        (40.2502, 17.8625, None),
        (-104.95, 4.8081, 1.738),  # 25
        (-63.2558, 0.8798, None),
        (-54.3911, 4.0, 1.755),
        (95.3321, 26.7389, None),
        (-112.9414, 8.8411, 1.86966),
        (-48.7827, d30, None),  # 30
        (884.8504, 8.4057, 1.59282),
        (-49.7897, 1.341, None),
        (-48.5732, 1.5, 1.5927),
        (-118.6563, d34, None),
        (124.7889, 4.2132, 1.497),  # 35
        (-452.7077, d36, None),
        (37.9676, 5.0449, 1.5927),
        (82.2476, 4.8051, None),
        (0.0, 5.8531, None),
        (75.3966, 1.5, 1.5168),  # 40
        (24.9998, 18.9187, None),
        (-39.0137, 1.5, 1.738),
        (127.2927, 0.7001, None),
        (120.8203, 7.6343, 1.437),
        (-41.8249, d45, None),  # 45
        (68.4255, 9.259, 1.497),
        (-93.001, d47, None),
        (54.8059, 2.5, 1.673),
        (37.5905, 3.3598, None),
        (44.2451, 14.5266, 1.437),  # 50
        (-76.056, 15.32, None),
        (0.0, 41.779, 1.5168),
        (0.0, d53, None),  # 53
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
