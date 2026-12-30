"""Wide-angle lens, 6 elements, 2.26 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-95.0, 0.3109, -0.29945, 0.25659, -0.12164, 0.012894, 0.013382, -0.0046443, 0.0, 0.0),
    2: (-0.6944, 0.39926, -0.18492, 0.09064, 0.00070243, 0.7023, -1.0676, 0.27317, 0.0, 0.0),
    3: (-0.0424, -0.059317, 0.18295, -1.5514, 5.4179, -10.772, 10.787, -4.1913, 0.0, 0.0),
    4: (0.8435, 0.033884, 0.26225, -2.6769, 15.577, -47.227, 70.88, -35.253, 0.0, 0.0),
    6: (4.6169, 0.034374, -0.77913, 11.264, -102.41, 563.13, -1912.1, 3913.1, -4420.3, 2113.6),
    7: (1.4449, -0.15107, -0.17665, 3.2241, -19.332, 71.475, -171.77, 255.41, -210.0, 71.991),
    8: (5.0, -0.48375, -0.22995, 4.2143, -20.637, 65.882, -137.8, 178.56, -128.14, 38.707),
    9: (-11.1773, -0.19779, -0.30727, 2.4634, -8.0697, 17.165, -23.489, 19.737, -9.2521, 1.8595),
    10: (5.0, 0.11327, -0.26411, 0.81749, -2.4625, 5.4353, -7.2284, 5.5258, -2.2524, 0.37822),
    11: (-0.0144, -0.31576, 1.0054, -2.1589, 3.441, -3.5915, 2.2106, -0.59839, -0.030851, 0.033776),
    12: (-8.736, -0.29933, -0.20646, 1.0758, -1.9552, 2.0785, -1.3849, 0.56153, -0.12495, 0.011609),
    13: (-2.9484, -0.33747, 0.36267, -0.28681, 0.15711, -0.058553, 0.014364, -0.002202, 0.00018979, -6.9573e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (100.0, 0.25, 1.54),  # 1
    (1.8238, 0.2943, None),
    (1.5057, 0.3236, 1.67),
    (1.7518, 0.2582, None),
    (INF, 0.05, None),  # 5
    (3.1013, 0.594, 1.55),
    (-1.6044, 0.1606, None),
    (-9476.929, 0.25, 1.67),
    (3.2892, 0.0943, None),
    (-8.028, 0.7699, 1.55),  # 10
    (-1.486, 0.3702, None),
    (1.2296, 0.5422, 1.54),
    (0.7974, 0.3588, None),
    (INF, 0.21, 1.52),
    (INF, 0.6271, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11422341B2/table-10")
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
