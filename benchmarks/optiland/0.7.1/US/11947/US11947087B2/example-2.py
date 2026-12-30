"""Miniature camera lens, 5 elements, 3.63 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.08738263, -0.01484794, 0.2343453, -1.91435, 8.370375, -21.72061, 34.23647, -32.2461, 16.66603, -3.649447),
    3: (0.5159893, -0.3940857, -1.201658, 13.74961, -54.97832, 128.3613, -187.6625, 168.3651, -84.6439, 18.23811),
    4: (0.9534546, -0.4853926, -1.068783, 14.84948, -59.81522, 138.8654, -201.339, 179.1137, -89.0923, 18.89822),
    5: (-1.066967, 0.02518315, -3.161572, 31.20328, -158.5349, 501.9304, -1011.367, 1259.282, -882.3785, 266.2613),
    6: (-1.0, -0.02822121, -2.410789, 18.27395, -84.60972, 246.3512, -453.7118, 512.6048, -324.5385, 88.57284),
    7: (-1.0, -0.1413775, 0.08793969, -1.197918, 4.799631, -10.92398, 15.11163, -12.60304, 5.846298, -1.142116),
    8: (0.0, 0.0660546, -0.3753137, 0.7248172, -1.281163, 1.652152, -1.460787, 0.8268979, -0.2642727, 0.0362),
    9: (-2.314011, 0.07177787, -0.2777709, 0.4540283, -0.5097521, 0.3921725, -0.1732363, 0.03529659, -0.00090493, -0.0004676916),
    10: (21.71846, -0.3499849, 0.2124389, -0.03932331, -0.01873234, 0.01590078, -0.005457216, 0.001030084, -0.0001029953, 4.236171e-06),
    11: (-5.799982, -0.213555, 0.1858305, -0.1223597, 0.05662121, -0.01789417, 0.003698436, -0.0004699846, 3.282584e-05, -9.463898e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3535, None),  # 1
    (1.3731, 0.6192, 1.544),
    (3.2879, 0.04, None),
    (3.0454, 0.205, 1.671),
    (2.5197, 0.3584, None),  # 5
    (INF, 0.3929, 1.535),
    (INF, 0.3716, None),
    (-4.8278, 0.5599, 1.544),
    (-1.1764, 0.2007, None),
    (12.5693, 0.4513, 1.535),  # 10
    (1.1042, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.4994, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11947087B2/example-2")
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
