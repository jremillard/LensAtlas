"""Wide-angle lens, 7 elements, 1 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.08881, -0.02711, 0.007969, -0.0006118),
    4: (0.0, 0.1172, -0.04897, 0.02556, -0.001397),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.0, 0.5, 1.7725),  # 1
    (2.016, 1.793, None),
    (-10.108, 1.149, 1.49176),
    (6.008, 1.95, None),
    (-16.636, 1.3, 1.84666),  # 5
    (-3.553, 1.88, None),
    (95.609, 0.3, 1.84666),
    (2.691, 2.0, 1.51633),
    (-3.867, 0.03, None),
    (4.862, 0.3, 1.84666),  # 10
    (2.512, 1.3, 1.7725),
    (-8.951, 0.0, None),
    (INF, 0.422, 1.51633),
    (INF, 2.622, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861999A/embodiment-4")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[11:-1])
print(json.dumps(out))
