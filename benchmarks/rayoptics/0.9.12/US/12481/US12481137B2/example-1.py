"""Wide projection zoom with an intermediate image, 7.22 to 7.72 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 45
EPD = 0.36  # no value depends on it
DISTANCE = 1100.0  # of the object

POSITIONS = {  # d32, d34, d36, d42, d47, d59
    1: (5.4491, 9.3254, 76.8535, 2.0076, 19.588, 1.01142),
    2: (4.6995, 9.6493, 74.297, 6.2752, 18.3026, 1.01655),
    3: (3.7601, 10.0398, 71.5047, 10.9585, 16.9605, 1.02348),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 3.3982e-05, -1.51102e-07, -4.58997e-08, 1.59795e-09, -1.70289e-11, -4.8339e-14, 2.30699e-15, -1.29896e-17),
    2: (-0.796856, 7.17508e-05, -4.26012e-06, 3.28783e-09, 8.82707e-11, -4.4175e-14, 3.6055e-14, 3.79852e-16, -1.13853e-17),
    11: (0.0, 0.0, -2.0296e-05, 0.0, -3.69442e-08, 0.0, -1.54744e-10, 0.0, -9.62371e-13),
    12: (0.0, 0.0, 4.14867e-06, 0.0, 6.06723e-09, 0.0, -2.46057e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d32, d34, d36, d42, d47, d59):
    """Surfaces 1 to 59: radius (0 is flat), thickness, index."""
    return [
        (119.5264, 9.9579, 1.5094),  # 1
        (35.2607, 22.3846, None),
        (80.7775, 3.5446, 1.72916),
        (36.6353, 9.487, None),
        (62.5207, 2.5, 1.8348),  # 5
        (27.6731, 21.997, None),
        (-70.1591, 8.219, 1.8042),
        (594.6948, 1.3394, None),
        (124.6402, 5.548, 1.8042),
        (-72.6213, 12.4959, None),  # 10
        (-26.3161, 9.3128, 1.51633),
        (-19.6019, 0.2, None),
        (-98.6078, 7.0989, 1.497),
        (-26.0363, 1.6282, None),
        (-30.523, 2.5, 1.86966),  # 15
        (462.485, 1.1829, None),
        (-1029.0834, 11.2167, 1.497),
        (-32.78, 5.0602, None),
        (97.1052, 10.5807, 1.497),
        (-116.9086, 0.2, None),  # 20
        (1514.5383, 2.5, 1.69895),
        (112.8129, 44.4317, None),
        (182.0588, 11.7047, 1.92286),
        (-210.3722, 0.2, None),
        (48.6107, 8.962, 1.92286),  # 25
        (62.6661, 0.2, None),
        (45.1954, 9.3613, 1.92286),
        (56.6265, 8.7146, None),
        (231.842, 3.4929, 1.8042),
        (53.1519, 31.1312, None),  # 30
        (-42.1971, 11.0, 1.92286),
        (-44.8182, d32, None),
        (-66.0325, 10.9881, 1.738),
        (105.9707, d34, None),
        (-195.8925, 9.9652, 1.86966),  # 35
        (-51.8173, d36, None),
        (787.2131, 15.0, 1.59282),
        (-62.2367, 4.3015, None),
        (-64.0319, 2.0, 1.5927),
        (-221.3221, 0.2, None),  # 40
        (170.8487, 4.6426, 1.497),
        (-170.8487, d42, None),
        (39.4646, 5.4798, 1.5927),
        (100.3976, 3.0994, None),
        (0.0, 5.2289, None),  # 45
        (79.8946, 1.5, 1.51633),
        (29.2549, d47, None),
        (-47.2073, 1.5, 1.738),
        (75.8606, 2.9834, None),
        (261.0024, 5.8155, 1.437),  # 50
        (-50.0564, 1.0, None),
        (70.7116, 8.6575, 1.497),
        (-91.0729, 7.7424, None),
        (54.1499, 2.5, 1.673),
        (39.0721, 3.0653, None),  # 55
        (44.6094, 20.6151, 1.437),
        (-65.2606, 15.56, None),
        (0.0, 41.779, 1.5168),
        (0.0, d59, None),  # 59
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
