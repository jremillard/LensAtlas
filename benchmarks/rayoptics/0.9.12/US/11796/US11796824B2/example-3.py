"""Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.39 to 2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.05  # no value depends on it

POSITIONS = {  # d24, d27, d40
    1: (19.5897, 2.7933, 0.4156),
    2: (18.3388, 3.2513, 1.2085),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.832134248, 0.0290677620147, -0.003269418330625, 0.0007225874365129, -3.822258705591e-05, -0.0002260729985462, 8.855193328886e-05, -1.04142912197e-06, -5.046646620662e-06, 6.578257469128e-07, 1.087513534552e-07, -2.600501024437e-08, -5.962743448256e-10, 4.567098020681e-10, -1.303439041577e-11, -3.886528325337e-12, 2.16551849912e-13, 1.305302627213e-14, -9.51088899629e-16),
    2: (-6.000006118, 0.03019741761502, -0.006024948159679, 0.002380075610872, -0.001010606168745, 0.0001111369223068, 5.3647186128e-05, -9.351231032293e-06, -3.026282900604e-06, 6.379192535189e-07, 7.670692085368e-08, -2.1217193859e-08, -7.375797644743e-10, 3.644749839804e-10, -2.872605150011e-12, -3.178866396444e-12, 1.065091406867e-13, 1.108972211837e-14, -5.591029546859e-16),
    21: (0.0, 8.3808219079e-19, 0.00482627093874, -0.00120937872377, 7.956414194127e-05, 0.0002849684302349, -0.0001096329628903, -4.553144826868e-05, 1.914252949533e-05, 4.58766200058e-06, -1.907964597799e-06, -2.874822191036e-07, 1.181443853803e-07, 1.062833841395e-08, -4.392331637264e-09, -2.090591340029e-10, 8.885053427059e-11, 1.671935123338e-12, -7.480794303268e-13),
    22: (0.0, -2.388717098699e-18, 0.007040835119453, -0.002510632986038, 0.0007463645977771, 0.0003319112485584, -0.0002543497172143, -1.046250771162e-05, 2.756189033687e-05, -5.846123584646e-07, -1.74877251956e-06, 5.052107565628e-08, 7.454937658422e-08, -1.272341273543e-09, -2.138848394581e-09, 9.794370207079e-12, 3.676690687416e-11, 2.832209972213e-14, -2.789196397935e-13),
}  # fmt: skip


def rows(d24, d27, d40):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-6.8896, 1.1208, 1.53158),  # 1
        (-115.9852, 0.8488, None),
        (9.6318, 0.3603, 1.7725),
        (4.8172, 0.9955, None),
        (7.2434, 0.2502, 1.84666),  # 5
        (3.6775, 1.0029, None),
        (6.6702, 0.2202, 1.7725),
        (2.9042, 3.4089, None),
        (-4.0577, 1.3618, 1.48749),
        (-13.5204, 0.0819, None),  # 10
        (-9.7773, 1.4911, 1.51742),
        (-6.392, 0.4484, None),
        (17.6262, 1.0004, 1.80518),
        (-64.0709, 0.7458, None),
        (0.0, 0.9356, 1.7725),  # 15
        (-11.8235, 8.7708, None),
        (7.5776, 2.5095, 1.497),
        (-7.5776, 0.2602, 1.84666),
        (5.9843, 3.2402, 1.59282),
        (-8.6573, 0.7438, None),  # 20
        (-14.2617, 0.8006, 1.51633),
        (-9.4806, 5.2899, None),
        (12.7876, 1.6962, 1.84666),
        (0.0, d24, None),
        (10.7425, 0.2001, 1.84666),  # 25
        (4.8597, 1.5346, 1.8061),
        (-41.2062, d27, None),
        (-67.9167, 0.1801, 1.84666),
        (4.1247, 1.0073, 1.51633),
        (0.0, 0.9006, None),  # 30
        (0.0, 0.1363, None),
        (9.4289, 0.6434, 1.80518),
        (-14.8126, 2.8544, None),
        (-4.9948, 0.5411, 1.713),
        (-3.7011, 0.5904, None),  # 35
        (-3.1425, 0.2001, 1.79952),
        (6.6324, 1.3907, 1.497),
        (-7.1929, 0.1769, None),
        (27.048, 1.6356, 1.497),
        (-4.7036, d40, None),  # 40
        (53.4429, 1.0687, 1.84666),
        (-19.7608, 2.5674, None),
        (0.0, 4.6032, 1.51633),
        (0.0, 0.6004, 1.48749),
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
