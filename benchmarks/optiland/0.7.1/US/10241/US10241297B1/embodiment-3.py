"""Miniature camera lens, 7 elements, 3.899 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.016586, -0.00019826, -0.0042473, -0.062579, 0.060945, 0.011668, -0.024366),
    2: (-98.695, 0.051443, -0.071549, 0.021706, -0.025159, -0.0456, 0.11553, -0.060869),
    3: (1.1007, 0.036029, -0.053673, 0.088441, -0.040403, -0.064838, 0.11537, -0.045538),
    4: (121.45, -0.027254, 0.066431, -0.086026, 0.16418, -0.028027, -0.15269, 0.11567),
    5: (0.0, -0.11433, -0.049799, 0.052307, -0.0072817, 0.010028, 0.0, 0.0),
    6: (0.0, -0.02391, 0.0020679, 0.023719, -0.0021568, -0.0070088, 0.0, 0.0),
    7: (28.126, -0.024479, 0.061353, 0.0082024, -0.018962, 0.0033941, 0.0056893, -0.0059406),
    8: (-1.7106, -0.057532, 0.036877, -0.0088412, 0.010303, 0.001606, -0.00080324, -0.00074765),
    9: (-0.54793, 0.018352, 0.016788, 0.00068965, -0.0015861, -0.0003675, 0.000173, -1.0881e-05),
    10: (-3.1374, -0.052136, 0.038753, -0.0049531, -0.00044929, -5.9451e-05, -1.2935e-05, 1.0229e-05),
    11: (59.041, -0.0070034, -0.0014685, -0.00027421, -5.2462e-05, -1.1112e-05, 3.4419e-06, 6.052e-07),
    12: (-23.877, -0.010857, -0.0013243, 8.3364e-05, -9.1269e-05, 6.1746e-06, 1.4636e-06, -1.7981e-07),
    13: (-5.9841, -0.03534, 0.0034432, -0.00023049, 2.3441e-05, 2.0925e-06, -4.3687e-07, -2.3803e-08),
    14: (-5.3584, -0.027996, 0.0033778, -8.3183e-05, -1.8164e-05, 7.8728e-07, 1.4043e-07, -1.7515e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.012, 0.22, 1.9229),  # 1
    (7.594, 0.025, None),
    (2.099, 0.489, 1.8208),
    (11.723, 0.491, None),
    (-377.993, 0.21, 1.6613),  # 5
    (6.692, 0.104, None),
    (-14.434, 0.403, 1.6613),
    (-11.547, 0.407, None),
    (-2.842, 0.746, 1.5352),
    (-0.987, 0.03, None),  # 10
    (25.283, 0.562, 1.5352),
    (3.393, 0.05, None),
    (2.25, 0.32, 1.6713),
    (1.163, 0.729, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.5, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10241297B1/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
