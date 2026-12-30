"""Wide projection zoom with an intermediate image, 7.25 to 7.77 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1065.7157  # of the object

POSITIONS = {  # d30, d36, d45, d47, d49, d53
    1: (80.2537, 2.013, 3.0, 4.3983, 4.3068, 1.00665),
    2: (77.1802, 5.0864, 2.9143, 4.3721, 4.4187, 1.01903),
    3: (73.8099, 8.4567, 2.6517, 4.5535, 4.5, 1.02147),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.000127352, -2.46395e-07, -6.78194e-08, 1.82353e-09, -1.58698e-11, -6.23368e-14, 2.06906e-15, -1.04258e-17),
    2: (-0.834168, 0.000166154, -3.92942e-06, 3.98305e-09, 8.75484e-11, -1.87356e-12, 3.13986e-14, 6.69332e-16, -8.78444e-18),
    9: (0.0, 0.0, -2.59408e-05, 0.0, -1.01204e-07, 0.0, 1.03376e-11, 0.0, -3.68227e-12),
    10: (0.0, 0.0, 6.01465e-06, 0.0, 4.28522e-09, 0.0, 4.82571e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d47, d49, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (1542.8587, 10.0, 1.5094),  # 1
        (49.5588, 20.9151, None),
        (61.91, 3.5, 1.8042),
        (35.4045, 8.9861, None),
        (58.8656, 2.5, 1.8042),  # 5
        (26.1599, 23.5599, None),
        (-48.391, 9.6062, 1.8042),
        (-45.5006, 10.682, None),
        (-24.827, 9.9066, 1.51633),
        (-17.2793, 0.2, None),  # 10
        (-60.9026, 7.1886, 1.497),
        (-24.1725, 0.2, None),
        (-25.6032, 2.5, 1.86966),
        (-12790.3569, 0.3863, None),
        (-810.612, 10.9814, 1.497),  # 15
        (-34.9384, 2.3162, None),
        (-470.053, 12.873, 1.497),
        (-45.0998, 52.1465, None),
        (112.5761, 13.5148, 1.92286),
        (-235.9295, 1.0461, None),  # 20
        (34.8175, 10.3486, 1.92286),
        (46.7712, 7.9838, None),
        (167.0096, 2.7457, 1.8042),
        (40.7111, 17.8294, None),
        (-99.8922, 4.6626, 1.738),  # 25
        (-63.6096, 1.0975, None),
        (-52.5698, 4.0, 1.755),
        (104.6639, 25.7617, None),
        (-110.8656, 9.5186, 1.86966),
        (-47.5964, d30, None),  # 30
        (1141.9359, 12.2166, 1.59282),
        (-49.3605, 1.41, None),
        (-47.9766, 1.5, 1.5927),
        (-114.6733, 0.2, None),
        (112.5103, 4.1499, 1.497),  # 35
        (-772.2745, d36, None),
        (39.3599, 4.8179, 1.5927),
        (84.4066, 6.2731, None),
        (0.0, 4.7513, None),
        (91.4971, 1.5, 1.5168),  # 40
        (25.9872, 19.8574, None),
        (-38.5472, 1.5, 1.738),
        (190.4775, 0.8173, None),
        (123.8259, 8.0545, 1.437),
        (-41.1857, d45, None),  # 45
        (75.0043, 8.9643, 1.497),
        (-89.9082, d47, None),
        (49.671, 2.5, 1.673),
        (36.6561, d49, None),
        (43.7701, 13.46, 1.437),  # 50
        (-103.1293, 15.32, None),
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
