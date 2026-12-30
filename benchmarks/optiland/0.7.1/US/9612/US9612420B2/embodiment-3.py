"""Miniature camera lens, 6 elements, 4.179 mm, f/2.2. Optiland 0.7.1.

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
    2: (-0.024935, 0.0061982, 0.016672, -0.040138, -0.011146, 0.094442, -0.075334, 0.0),
    3: (0.0, -0.030405, 0.14351, -0.16538, 0.018838, 0.052331, -0.038476, 0.0),
    4: (-51.838, -0.074446, 0.079806, 0.048021, -0.16577, 0.059351, 0.022383, 0.0),
    5: (-6.4561, -0.019008, 0.00018022, 0.16581, -0.27191, 0.1669, -0.013902, 0.0),
    6: (0.0, -0.0043935, -0.061166, -0.0052659, 0.064856, 0.00023961, -0.0085278, 0.0),
    7: (-16.306, -0.049958, -0.061745, 0.024649, -0.00028158, 0.02128, 0.0064907, 0.0),
    8: (0.0, -0.10094, -0.095643, 0.059408, -0.049779, 0.03317, 0.072937, -0.037742),
    9: (1.0634, -0.10246, -0.02583, 0.028091, 0.034309, -0.010113, 0.00010099, 0.0010632),
    10: (-4.9267, -0.040937, -0.0028879, 0.10001, -0.051184, -0.0019678, 0.0049226, -0.0012867),
    11: (-0.76844, 0.12842, -0.041892, 0.029362, 0.0096077, -0.0046092, -0.0037492, 0.0012418),
    12: (-22.471, -0.15481, 0.093432, -0.065842, 0.038488, -0.012234, 0.001905, -0.00011546),
    13: (-9.2959, -0.066522, 0.029355, -0.01368, 0.0044527, -0.00090839, 0.00010176, -4.7031e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.283, None),  # 1
    (1.692, 0.571, 1.532),
    (-11.08, 0.035, None),
    (3.396, 0.25, 1.64),
    (1.545, 0.345, None),  # 5
    (-12.358, 0.38, 1.532),
    (-2.679, 0.135, None),
    (-3.806, 0.275, 1.532),
    (-4.518, 0.233, None),
    (-0.915, 0.384, 1.64),  # 10
    (-1.216, 0.03, None),
    (2.236, 1.083, 1.532),
    (1.89, 0.632, None),
    (INF, 0.21, 1.517),
    (INF, 0.594, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9612420B2/embodiment-3")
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
