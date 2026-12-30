"""Wide-angle lens, 8 elements, 10.19 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.28068e-06, 1.17264e-06, 1.26655e-08, -3.07829e-10),
    2: (0.0, 0.000215124, 5.25881e-06, -6.21104e-08, 4.63043e-10),
    15: (0.0, -0.00284723, 2.80342e-05, 0.0, 0.0),
    16: (0.0, -0.00224242, -2.60492e-05, 0.0, 0.0),
    17: (0.0, -0.00221403, 3.30765e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.053, 3.5, 1.5316),  # 1
    (29.092, 3.54, None),
    (75.292, 2.9, 2.001),
    (6.864, 8.58, None),
    (27.784, 0.5, 1.83481),  # 5
    (8.223, 0.1, None),
    (9.912, 2.17, 1.5927),
    (-9.576, 2.96, None),
    (INF, 1.73, None),
    (11.755, 2.35, 1.497),  # 10
    (-8.572, 3.94, None),
    (-4.812, 1.4, 1.95906),
    (-19.811, 0.1, None),
    (20.63, 4.0, 1.5316),
    (-117.854, 0.1, None),  # 15
    (6.463, 2.48, 1.5316),
    (2532.55, 2.37, None),
    (INF, 1.0, 1.51633),
    (INF, 1.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11927723B2/example-4")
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
