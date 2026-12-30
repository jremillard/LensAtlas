"""Projection television lens with liquid cooling, 110.52 mm F/1.1, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.543  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.4064e-06, 8.4568e-10, -4.3914e-13, 8.2383e-17),
    4: (0.0, -1.3621e-06, 1.2674e-09, -6.8305e-13, 1.4776e-16),
    11: (0.0, -1.911e-06, 7.4199e-10, -1.5371e-12, 6.342e-17),
    12: (0.0, -1.4887e-06, 8.1016e-12, -7.9555e-13, 8.8071e-18),
    13: (0.0, -6.5405e-07, -5.5931e-10, 6.9976e-13, -2.6187e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (90.775, 25.0, 1.59162),  # 1
    (-1064.7, 1.0, None),
    (123.11, 5.0, 1.49425),
    (98.091, 13.0, None),
    (-304.14, 5.0, 1.7049),  # 5
    (156.1, 18.02, None),
    (69.091, 26.0, 1.59162),
    (-108.76, 5.0, 1.62444),
    (-185.36, 1.0, None),
    (INF, 11.036, None),  # 10
    (162.12, 8.8, 1.49425),
    (-863.74, 11.425, None),
    (-67.517, 8.0, 1.49425),
    (-54.659, 8.0, None),
    (-48.276, 5.5, 1.62444),  # 15
    (-334.62, 26.0, 1.41651),
    (INF, 14.15, 1.5398),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048940A/example-4")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
