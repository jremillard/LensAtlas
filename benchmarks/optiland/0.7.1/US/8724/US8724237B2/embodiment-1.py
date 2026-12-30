"""Miniature camera lens, 6 elements, 4.19 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.589, -0.018071, -0.015967, 0.021813, -0.046214, 0.018242, 0.00045905, 0.0),
    3: (-14.38, -0.071085, -0.018911, 0.016202, 0.027698, -0.044151, 0.017411, 0.0),
    4: (-75.96, -0.067691, -0.026848, 0.059244, 0.011607, -0.028157, 0.0033458, 0.0),
    5: (-14.59, -0.01936, -0.15316, 0.26367, -0.22422, 0.09685, -0.019795, 0.0),
    6: (-8.0867e-14, 0.025729, -0.12317, 0.10096, -0.064078, 0.033307, -0.006503, 0.0),
    7: (0.72065, -0.063063, 0.067563, -0.13507, 0.12638, -0.055035, 0.010135, 0.0),
    8: (-8.12, -0.090656, 0.031546, 0.0079936, -0.022982, 0.011851, -0.0023432, 0.0),
    9: (-14.557, -0.040141, -0.034661, 0.040779, -0.024735, 0.0077689, -0.0010589, 3.1959e-05),
    10: (-76.003, -0.0092172, -0.01737, -0.019051, 0.030515, -0.014032, 0.0029893, -0.00026721),
    11: (-3.822, -0.033132, 0.00074665, -0.022051, 0.027584, -0.010737, 0.0018152, -0.00012006),
    12: (-7.4034, 0.017465, -0.13466, 0.11126, -0.04503, 0.0098398, -0.0010866, 4.605e-05),
    13: (-5.442, -0.059954, 0.016331, -0.0025123, 0.0001227, 1.2152e-05, -1.5654e-06, 3.8326e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.148, None),  # 1
    (2.205, 0.371, 1.544),
    (3.543, 0.151, None),
    (5.497, 0.524, 1.535),
    (-3.278, 0.053, None),  # 5
    (-20.571, 0.25, 1.634),
    (3.143, 0.418, None),
    (2.544, 0.302, 1.634),
    (2.559, 0.384, None),
    (-6.734, 0.874, 1.544),  # 10
    (-1.018, 0.214, None),
    (-18.113, 0.563, 1.535),
    (1.105, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.439, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724237B2/embodiment-1")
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
