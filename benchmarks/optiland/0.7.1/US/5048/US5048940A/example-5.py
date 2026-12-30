"""Projection television lens with liquid cooling, 112.6 mm F/1.1, example 5. Optiland 0.7.1.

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
    3: (0.0, -1.3369e-06, 8.1842e-10, -4.5236e-13, 8.464e-17),
    4: (0.0, -1.295e-06, 1.1607e-09, -6.4488e-13, 1.3075e-16),
    11: (0.0, -1.9195e-06, 7.3737e-10, -1.4862e-12, 6.6802e-17),
    12: (0.0, -1.2723e-06, -6.5252e-11, -8.5673e-13, 3.4802e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (86.086, 25.0, 1.59162),  # 1
    (-987.32, 1.0, None),
    (116.06, 5.0, 1.49425),
    (102.47, 13.0, None),
    (-290.41, 5.0, 1.7049),  # 5
    (156.85, 21.782, None),
    (74.87, 26.0, 1.59162),
    (-101.94, 5.0, 1.62444),
    (-202.26, 1.0, None),
    (INF, 13.013, None),  # 10
    (177.93, 8.8, 1.49425),
    (-487.45, 20.455, None),
    (-55.328, 5.5, 1.62444),
    (-334.62, 26.0, 1.41651),
    (INF, 14.147, 1.5398),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048940A/example-5")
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
