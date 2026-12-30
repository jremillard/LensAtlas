"""Miniature camera lens, 3 elements, 4.298 mm, f/4.15. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.624549, -0.0320099, -0.0877267, 0.438838, -0.772154, 0.0),
    2: (-4.29483, -0.039659, -0.0349514, 0.0322673, -0.0138774, 0.0),
    3: (-7.39263, -0.054543, 0.0671626, -0.0589742, 0.0316951, -0.00638272),
    4: (-1.564923, 0.0291194, 0.0099504, -0.00316406, 0.000604822, -1.51858e-05),
    5: (-5.25824, -0.00217915, -0.0011808, 0.000155145, 5.72196e-05, -1.12386e-05),
    6: (-5.2139, -0.0239973, 0.00544891, -0.00151952, 0.000257636, -1.81089e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.859, 1.2, 1.58313),  # 1
    (-2.876, 1.0, None),
    (-1.211, 0.8, 1.607),
    (-3.191, 0.1, None),
    (1.309, 1.12, 1.525),  # 5
    (1.947, 0.64, None),
    (INF, 0.3, 1.51633),
    (INF, 0.2, None),
    (INF, 0.45, 1.51633),
    (INF, 0.494039, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7196855B2/example-5")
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
