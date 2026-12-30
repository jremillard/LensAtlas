"""Miniature camera lens, 6 elements, f/1.801. Optiland 0.7.1.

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
    1: (-0.001423, 0.003841, -0.010465, 0.015938, 0.020409, -0.073628, 0.068456, -0.02124),
    2: (-0.44367, -0.10986, 0.13785, -0.11615, 0.064739, -0.027724, 0.0074845, -0.0016282),
    3: (-0.57909, -0.21365, 0.34388, -0.14238, -0.4606, 1.3201, -1.8001, 1.4122),
    4: (0.11124, -0.14067, 0.25965, -0.10587, -0.059925, 0.079733, -0.013742, 0.0083297),
    5: (0.94576, -0.096787, -0.32332, 1.9186, -6.3961, 12.989, -16.744, 13.322),
    6: (5.9903, -0.17748, -0.00028905, 0.45813, -1.4589, 2.1868, -2.0206, 1.207),
    7: (-247.42, -0.31796, 0.17328, 0.049938, -0.22366, 0.23113, -0.32521, 0.35184),
    8: (2.5261, -0.27682, 0.079375, 0.15396, -0.24582, 0.16481, -0.067596, 0.021476),
    9: (4.8104, -0.050446, -0.11556, 0.034127, 0.098794, -0.12638, 0.071652, -0.024513),
    10: (-2.9832, 0.044122, -0.11838, 0.065669, -0.017137, 0.0098329, -0.0059724, 0.0017125),
    11: (-3.0068, -0.17462, 0.077134, -0.0091244, -0.00088196, 0.00020451, 3.0225e-05, -1.0756e-05),
    12: (-16.217, -0.1192, 0.065648, -0.025435, 0.006523, -0.0010913, 0.00011214, -6.4193e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.594, 0.736, 1.5439),  # 1
    (5.827, 0.101, None),
    (8.447, 0.219, 1.6713),
    (3.872, 0.31, None),
    (10.357, 0.401, 1.5439),  # 5
    (15.959, 0.182, None),
    (48.142, 0.288, 1.6713),
    (12.395, 0.305, None),
    (25.644, 0.57, 1.5439),
    (-1.826, 0.527, None),  # 10
    (-3.034, 0.368, 1.5352),
    (2.24, 0.3, None),
    (INF, 0.11, 1.5168),
    (INF, 0.49, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314060B2/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
