"""Small camera lens with a diffractive surface, 3.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.58756  # um
STOP = 4
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 9.101e-06, -6.4422e-06, 0.0),
    6: (0.0, 0.011402, -9.8667e-05, 0.00015019),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.9329, 2.1359, 1.58423),  # 1
    (1.9115, 0.0, 1000.0),
    (1.9114, 1.505, None),
    (INF, 1.3716, None),
    (4.6967, 3.3378, 1.6968),  # 5
    (-2.9928, 1.8296, None),
    (INF, 0.75, 1.48749),
    (INF, 1.2084, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5841586A/example-19")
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
