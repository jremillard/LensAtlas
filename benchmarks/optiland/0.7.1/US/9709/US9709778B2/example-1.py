"""Wide-angle lens, 9 elements, 5.74 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-62.350889, 0.00096949517, -3.2954332e-05, 1.1950989e-06, 1.1327541e-07),
    6: (7.9874619, -5.2068302e-05, 3.1563654e-05, -3.1738709e-06, 2.7159277e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.7182, 2.1, 1.85026),  # 1
    (3.7838, 1.5112, None),
    (16.1324, 0.8, 1.497),
    (5.1165, 2.4119, None),
    (19.8551, 2.8, 1.902),  # 5
    (-14.203, 0.166, None),
    (-11.797, 3.0, 1.53172),
    (8.032, 0.4998, None),
    (INF, 0.4, None),
    (8.2024, 3.2, 1.497),  # 10
    (-8.2024, 0.1, None),
    (-1721.5094, 3.7326, 1.497),
    (-4.9157, 0.8, 1.85026),
    (-10.0109, 0.798, None),
    (17.264, 4.012, 1.497),  # 15
    (-6.2223, 2.1999, 1.83481),
    (-11.4804, 0.6025, None),
    (INF, 0.964, 1.51633),
    (INF, 8.4274, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9709778B2/example-1")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[16:-1])
print(json.dumps(out))
