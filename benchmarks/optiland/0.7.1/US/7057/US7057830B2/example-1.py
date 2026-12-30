"""Cinema projection lens 35 mm F/1.7, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.31052e-07, 5.2398e-10, -1.31713e-11, 3.19473e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.068, 10.521, 1.5168),  # 1
    (21.464, 13.354, None),
    (-126.324, 13.711, 1.72916),
    (-52.802, 5.0, None),
    (INF, 6.089, None),  # 5
    (29.103, 16.346, 1.6405),
    (-51.643, 4.476, None),
    (-29.981, 1.8, 1.5927),
    (26.691, 4.0, None),
    (-153.321, 1.8, 1.80809),  # 10
    (63.875, 1.65, None),
    (169.672, 4.8, 1.6405),
    (-38.663, 0.1, None),
    (53.566, 7.0, 1.755),
    (-67.549, 31.898, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7057830B2/example-1")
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
