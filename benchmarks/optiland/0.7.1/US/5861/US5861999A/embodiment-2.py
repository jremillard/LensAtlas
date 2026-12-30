"""Super wide angle camera lens, 7 elements, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.03033, -0.0043125, 0.00046329, -2.4092e-05),
    4: (0.0, 0.050708, -0.0052255, 0.0034087, -0.00073846),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.592, 0.36, 1.7725),  # 1
    (3.238, 1.619, None),
    (-6.981, 1.799, 1.49176),
    (3.485, 3.231, None),
    (-11.389, 0.648, 1.84666),  # 5
    (-4.026, 0.98, None),
    (INF, 2.319, None),
    (17.988, 0.324, 1.84666),
    (2.907, 1.439, 1.51633),
    (-5.17, 0.036, None),  # 10
    (4.05, 0.324, 1.84666),
    (2.479, 1.691, 1.7725),
    (-10.343, 0.0, None),
    (INF, 0.432, 1.51633),
    (INF, 2.467, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861999A/embodiment-2")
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
