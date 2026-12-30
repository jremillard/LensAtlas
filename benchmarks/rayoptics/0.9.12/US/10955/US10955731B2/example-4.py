"""Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.4 to 2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.05  # no value depends on it

POSITIONS = {  # d26, d29, d34, d40
    1: (24.2926, 4.1887, 0.6458, 0.0724),
    2: (22.7793, 4.8168, 0.3625, 1.2409),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.596892783, 0.0294096605, 0.00254314952, -0.00299093675, 0.000690203693, -2.75622057e-06, -3.03379197e-05, 4.32859625e-06, 4.93579158e-07, -1.57177494e-07, 6.0171164e-10, 2.67116714e-09, -1.29189951e-10, -2.47313806e-11, 1.83026221e-12, 1.21478425e-13, -1.11469981e-14, -2.50421544e-16, 2.6238491e-17),
    2: (-2.95896304, 0.0394646509, -0.00989086482, 0.00409481963, -0.00121561661, 0.000194759505, -8.62176632e-06, -2.57358698e-06, 3.61666513e-07, 1.52636607e-08, -3.83523428e-09, -3.12298347e-10, 5.22161852e-11, 1.69771022e-12, -1.67572897e-13, -3.75983735e-14, 3.16409257e-15, -2.55888051e-17, -2.14529058e-18),
    23: (-5.76816872, -2.82131063e-17, 0.00174094669, -0.00358482466, 0.0038130634, -0.000582333466, -0.000611459156, 0.000153749482, 7.82158145e-05, -2.76661632e-05, -4.15138861e-06, 2.34864643e-06, 2.36691118e-08, -9.8489961e-08, 5.39474271e-09, 2.02156259e-09, -1.83699968e-10, -1.63045515e-11, 1.85130929e-12),
    24: (-0.569977131, -3.12244935e-17, 0.00446947708, -0.00473744684, 0.00294648417, 0.000633671754, -0.000898804578, 2.41996323e-05, 0.000140479541, -2.38947838e-05, -9.73823293e-06, 2.74866904e-06, 2.62258605e-07, -1.35268198e-07, 1.34869421e-09, 3.10562024e-09, -1.89593945e-10, -2.7337308e-11, 2.47453151e-12),
}  # fmt: skip


def rows(d26, d29, d34, d40):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-6.2359, 0.8486, 1.53158),  # 1
        (-28.2241, 1.1732, None),
        (8.6363, 0.3519, 1.8919),
        (4.8875, 1.3519, None),
        (8.7563, 0.2542, 1.84666),  # 5
        (3.7666, 1.6261, None),
        (27.1732, 0.215, 1.62041),
        (4.8844, 3.7608, None),
        (-4.3942, 1.0672, 1.48749),
        (-7.7489, 0.4679, None),  # 10
        (-8.2994, 1.4574, 1.7725),
        (-7.2011, 2.2771, None),
        (446.1962, 1.3573, 1.53996),
        (-9.3869, 0.29, None),
        (14.9691, 0.5872, 1.84666),  # 15
        (32.7596, 11.7608, None),
        (9.1455, 3.1607, 1.497),
        (-6.493, 0.2757, 1.84666),
        (-8.9219, 0.4432, None),
        (-11.2173, 0.2737, 1.84666),  # 20
        (6.4125, 2.866, 1.497),
        (-10.2691, 2.9067, None),
        (-12.6928, 0.7289, 1.51007),
        (-7.4063, 4.888, None),
        (15.7427, 2.0255, 1.7725),  # 25
        (-63.6096, d26, None),
        (10.2332, 0.4204, 1.84666),
        (5.5256, 1.6492, 1.7495),
        (-62.6221, d29, None),
        (10.5774, 0.1955, 1.84666),  # 30
        (4.1526, 0.798, 1.51823),
        (-67.8958, 0.4102, None),
        (-4.8371, 0.458, 1.58913),
        (-4.9465, d34, None),
        (0.0, 3.9364, None),  # 35
        (-4.0669, 0.1975, 1.62041),
        (6.7511, 1.3081, 1.497),
        (-7.6316, 0.149, None),
        (26.1405, 1.6069, 1.497),
        (-5.872, d40, None),  # 40
        (14.9937, 0.8491, 1.84666),
        (-43.649, 2.8269, None),
        (0.0, 5.8658, 1.7432),
        (0.0, 0.2053, 1.51633),
        (0.0, 0.0, None),  # 45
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
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
