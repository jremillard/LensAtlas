"""Projection system with a convex mirror in front, 17 lenses, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.5462485889, -0.001110299279673, 0.0009853125147234, -5.340623949575e-05, -5.554493334923e-05, 5.936735189476e-06, 1.247918043068e-06, -1.940741592492e-07, -1.325503230163e-08, 3.196297099607e-09, 4.433900782206e-11, -3.017604344768e-11, 4.303276651765e-13, 1.657942160189e-13, -5.177883363366e-15, -4.934684770072e-16, 2.096055566634e-17, 6.155439310878e-19, -3.104398731658e-20),
    2: (124.7784966106, 0.124305135035, -0.4114883950985, 0.2932957431451, -0.01270257471454, -0.09089852238351, 0.03422172060134, 0.01186406076485, -0.009442086366085, 9.13107489525e-05, 0.001179309930794, -0.00019362422773, -7.102661860693e-05, 2.153612499748e-05, 1.371378013999e-06, -1.003473934124e-06, 4.572518925574e-08, 1.765308217186e-08, -1.8142613843e-09),
    3: (-0.1739430404, 0.1347031859684, -0.4719930934516, 0.2759131366671, 0.1801839195316, -0.2772749437989, 0.03818646733702, 0.0870940584366, -0.02887991910981, -0.01635712007709, 0.007638294318489, 0.00179807064315, -0.001079032031457, -0.0001171672260454, 8.839117425316e-05, 3.979390911246e-06, -3.895093433468e-06, -5.517685381523e-08, 7.208734111971e-08),
    12: (0.0, -0.001120338685336, 0.00510857479289, -0.02502754962011, 0.01148003884383, 0.008013070525196, -0.007190622966439, -0.0004966059196243, 0.001853633733967, -0.0002737683818921, -0.0002313114612633, 6.638935184335e-05, 1.345975636091e-05, -6.480284965266e-06, -1.409148117761e-07, 3.008457285498e-07, -1.919538759353e-08, -5.474052183971e-09, 6.206471619978e-10),
    13: (0.0, 0.00415783207396, -0.01195520896409, -0.005292791560705, 0.001762135069895, 0.003134044758392, -0.001011467238451, -0.0009947809154677, 0.0004804289257095, 9.954191921214e-05, -8.513764158623e-05, 9.167633544722e-07, 7.152599990976e-06, -8.427115834461e-07, -2.75156538521e-07, 5.606206842954e-08, 2.649196235972e-09, -1.193725020449e-09, 6.352358997404e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.397, -4.3087, "mirror"),  # 1
    (-42.4875, -0.6542, 1.53158),
    (-2.7105, -4.0918, None),
    (3.0187, -3.193, 1.7552),
    (7.1712, -0.7684, None),  # 5
    (-23.4501, -2.1806, 1.89286),
    (8.8576, -1.2928, None),
    (-11.3669, -1.9481, 1.6516),
    (5.6287, -0.2452, 1.84666),
    (-5.1213, -2.589, 1.53775),  # 10
    (7.7706, -1.6028, None),
    (5.4179, -0.7847, 1.51007),
    (4.1515, -3.3592, None),
    (-7.5923, -2.5191, 1.801),
    (-315.2503, -3.8407, None),  # 15
    (5.4932, -0.4326, 1.58267),
    (-7.8838, -2.461, None),
    (-42.5278, -2.2898, 1.788),
    (7.7059, -5.6796, None),
    (-8.4141, -2.142, 1.804),  # 20
    (6.9473, -0.2542, 1.84666),
    (48.9831, -2.458, None),
    (-2.454, -0.4287, 1.69895),
    (-1.9513, -1.0052, None),
    (INF, -1.3996, None),  # 25
    (2.4222, -0.9599, 1.59551),
    (-8.3222, -1.3047, 1.497),
    (4.4839, -0.066, None),
    (85.3914, -1.4995, 1.497),
    (4.1432, -1.3628, None),  # 30
    (-8.7165, -1.0317, 1.6968),
    (-232.6726, -2.5805, None),
    (INF, -5.8694, 1.51633),
    (INF, 0.00425028, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10466578B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
