"""Camera lens, 13 elements, 34.932 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -6.85594e-06, -2.49441e-08, 0.0, 0.0),
    22: (0.0, -1.0229e-06, -3.37115e-08, 5.56685e-11, -9.31598e-14),
    23: (0.0, -1.91502e-06, -1.26646e-08, 2.95197e-11, -3.66394e-14),
    24: (0.0, -6.33167e-07, -3.88608e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (221.544, 1.6, 1.6529),  # 1
    (32.653, 21.39, None),
    (-34.104, 1.6, 1.7588),
    (53.881, 11.59, 1.7511),
    (-53.881, 0.3, None),  # 5
    (147.171, 9.18, 1.9289),
    (-78.012, 0.3, None),
    (46.737, 8.63, 1.7394),
    (-368.586, 0.74, None),
    (-171.223, 1.6, 1.6696),  # 10
    (124.596, 0.96, None),
    (121.789, 1.6, 1.7349),
    (62.688, 6.3, None),
    (INF, 1.5, None),
    (39.716, 1.6, 1.9111),  # 15
    (29.065, 15.84, None),
    (28.855, 4.5, 1.7292),
    (63.221, 4.39, None),
    (-174.397, 1.3, 1.8026),
    (51.077, 4.77, None),  # 20
    (123.402, 6.0, 1.7308),
    (-49.612, 3.48, None),
    (160.144, 6.73, 1.8074),
    (-48.801, 0.5, None),
    (-56.892, 1.6, 1.93),  # 25
    (INF, 23.52, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302898B2/example-2")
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
