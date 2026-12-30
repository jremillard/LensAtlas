"""Wide projection zoom with an intermediate image, 7.25 to 7.77 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1065.7157  # of the object

POSITIONS = {  # d30, d36, d45, d47, d53
    1: (79.4673, 2.0, 2.9239, 4.4286, 1.00567),
    2: (76.3678, 5.0994, 2.9156, 4.4368, 1.01918),
    3: (73.0056, 8.4617, 2.7065, 4.646, 1.02245),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.000128839, -3.0833e-07, -6.71661e-08, 1.82141e-09, -1.58537e-11, -6.25886e-14, 2.06822e-15, -1.04113e-17),
    2: (-0.8319, 0.000167819, -3.91209e-06, 3.98957e-09, 8.43543e-11, -1.91614e-12, 3.12599e-14, 6.71655e-16, -8.70014e-18),
    9: (0.0, 0.0, -2.77656e-05, 0.0, -1.04848e-07, 0.0, -1.16343e-11, 0.0, -3.81206e-12),
    10: (0.0, 0.0, 6.6859e-06, 0.0, 4.30475e-09, 0.0, 5.04148e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d47, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (1285.5227, 10.0, 1.5094),  # 1
        (49.8306, 21.2107, None),
        (62.0265, 3.5, 1.8042),
        (35.0694, 9.109, None),
        (58.5456, 2.5, 1.8042),  # 5
        (26.1209, 23.7419, None),
        (-46.7213, 9.6128, 1.8042),
        (-44.1583, 10.2478, None),
        (-26.0175, 9.9063, 1.51633),
        (-16.9838, 0.2, None),  # 10
        (-50.1614, 6.6881, 1.497),
        (-23.5344, 0.2, None),
        (-24.6473, 2.5, 1.86966),
        (-585.5389, 0.311, None),
        (-393.4238, 10.8433, 1.497),  # 15
        (-33.3597, 3.2576, None),
        (-343.1156, 12.4736, 1.497),
        (-44.6686, 52.4013, None),
        (112.6594, 13.185, 1.92286),
        (-240.0437, 1.2091, None),  # 20
        (34.7069, 10.2763, 1.92286),
        (47.3552, 7.9435, None),
        (175.9954, 2.7028, 1.8042),
        (40.7977, 17.8398, None),
        (-100.3377, 4.7804, 1.738),  # 25
        (-61.8719, 1.144, None),
        (-51.0312, 4.0, 1.755),
        (106.3992, 25.0282, None),
        (-107.828, 9.6995, 1.86966),
        (-46.8668, d30, None),  # 30
        (980.2422, 13.4294, 1.59282),
        (-49.2161, 1.3819, None),
        (-47.8395, 1.5, 1.5927),
        (-112.1439, 0.2, None),
        (114.9362, 4.0619, 1.497),  # 35
        (-836.9211, d36, None),
        (39.0463, 4.7146, 1.5927),
        (80.2134, 6.8485, None),
        (0.0, 4.9632, None),
        (87.2348, 1.5, 1.5168),  # 40
        (25.407, 20.304, None),
        (-35.831, 1.5, 1.738),
        (333.8013, 0.6234, None),
        (184.1096, 7.8482, 1.437),
        (-39.5411, d45, None),  # 45
        (78.6134, 10.0478, 1.497),
        (-72.7747, d47, None),
        (53.0123, 2.5, 1.673),
        (36.5073, 2.1604, None),
        (40.3668, 13.9858, 1.437),  # 50
        (-111.2994, 15.32, None),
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
