"""Miniature camera lens, 6 elements, 6.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.47613

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0223, -0.0011003, -0.0022768, 0.005092, -0.0088843, 0.0074234, -0.0035514, 0.00068455),
    2: (-120.0, -0.035398, 0.11453, -0.13604, 0.099044, -0.044816, 0.011893, -0.0014456),
    3: (2.3534, -0.081394, 0.13448, -0.016993, -0.11723, 0.13995, -0.070811, 0.012952),
    4: (0.6819, -0.042393, 0.083937, -0.064221, 0.72807, -1.777, 2.0402, -0.93932),
    6: (3.1436, -0.075586, -0.15445, 1.1027, -2.8712, 5.0049, -4.6807, 1.6978),
    7: (-1.4105, -0.067543, -0.14522, 1.0098, -2.5128, 4.2189, -3.6276, 1.1445),
    8: (99.0, -0.034234, -0.041064, -0.021391, 0.2072, -0.32013, 0.35377, -0.1499),
    9: (14.708, -0.020165, -0.049064, 0.022026, -0.038391, 0.11786, -0.12843, 0.062373),
    10: (8.2733, -0.064545, -0.2448, 0.27074, -0.16076, -0.07912, 0.14239, -0.042864),
    11: (46.7927, -0.012535, -0.22312, 0.32978, -0.30281, 0.1764, -0.054419, 0.0066305),
    12: (-1.83, 0.040365, -0.057859, 0.028331, -0.0034661, -0.00084274, 0.00027589, -2.2237e-05),
    13: (-53.2715, -0.057925, 0.012632, -0.016923, 0.012317, -0.003944, 0.00061567, -3.8591e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6339, 0.9685, 1.55),  # 1
    (-27.167, 0.0423, None),
    (7.0546, 0.21, 1.67),
    (2.0274, 0.2704, None),
    (INF, 0.0462, None),  # 5
    (2.8511, 0.21, 1.55),
    (2.2916, 0.3712, None),
    (-189.5755, 0.3516, 1.65),
    (-5.4105, 0.7639, None),
    (-3.8429, 0.21, 1.55),  # 10
    (-15.9116, 1.0144, None),
    (-2.3778, 0.3332, 1.55),
    (-5.0157, 0.4172, None),
    (INF, 0.21, 1.52),
    (INF, 0.081, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644649B2/table-17")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=23.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
