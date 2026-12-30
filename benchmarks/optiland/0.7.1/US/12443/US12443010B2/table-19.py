"""Wide-angle lens, 7 elements, 2.1569 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-120.0, 0.00090719, -1.9002e-05, 7.5092e-07, -2.7227e-08, 6.5158e-10),
    4: (-1.3386, 0.0059715, 0.0003785, 2.2685e-06, 3.3608e-07, 3.0604e-07),
    5: (2.2546, -0.00554, 0.00041069, 1.6756e-05, -2.9208e-06, 1.0887e-06),
    6: (5.4197, -0.0070322, 0.00063452, -3.9466e-05, 5.9219e-06, -1.0475e-07),
    10: (-20.7513, -0.0040939, 0.00030297, -7.4436e-05, 4.6143e-05, -1.0335e-05),
    11: (-1.0, -0.00021695, 0.0018742, -0.0004732, 6.9285e-05, -4.1979e-06),
    12: (-26.3752, -0.0063853, 0.00065068, -3.7999e-05, 3.283e-06, -1.7631e-07),
    13: (-16.8919, -0.0013623, 2.2548e-05, 4.2354e-06, 3.4189e-07, -1.5655e-08),
    14: (0.0, -0.0009435, -5.0312e-05, 5.2635e-06, -5.8811e-07, 3.6735e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.6528, 1.3, 1.78),  # 1
    (5.8229, 3.1638, None),
    (19.88, 0.67, 1.52),
    (2.4565, 3.1552, None),
    (-5.2358, 1.24, 1.54),  # 5
    (-10.2055, 0.1448, None),
    (9.38, 2.6, 1.85),
    (-9.38, -0.1024, None),
    (INF, 0.2, None),
    (9.7229, 2.52, 1.64),  # 10
    (1.2856, 3.17, 1.54),
    (-8.582, 0.2721, None),
    (9.3, 2.0, 1.54),
    (-10.2313, 1.0026, None),
    (INF, 0.55, 1.52),  # 15
    (INF, 1.9962, None),
    (INF, 0.4, 1.52),
    (INF, 0.2, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12443010B2/table-19")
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
