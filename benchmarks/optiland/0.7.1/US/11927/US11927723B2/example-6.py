"""Wide-angle lens, 8 elements, 10.22 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.18124e-05, 3.93509e-08, -4.48875e-09, 4.72429e-12),
    14: (507.374, -0.00143699, 1.18112e-05, 0.0, 0.0),
    15: (0.0, 0.00031223, 1.59987e-05, 0.0, 0.0),
    16: (0.0, 0.00104756, -1.42433e-05, 0.0, 0.0),
    17: (0.0, -0.00149533, 1.20727e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.188, 3.2, 1.76802),  # 1
    (24.199, 3.29, None),
    (-228.889, 6.96, 2.001),
    (10.02, 8.81, None),
    (-18.328, 2.5, 1.92119),  # 5
    (-11.757, 9.91, None),
    (INF, 2.86, None),
    (8.135, 2.42, 1.497),
    (-24.121, 1.42, None),
    (-38.446, 4.0, 1.497),  # 10
    (-7.326, 0.23, None),
    (-6.263, 1.0, 1.8081),
    (-46.926, 1.95, None),
    (111.969, 3.81, 1.76802),
    (-7.016, 0.76, None),  # 15
    (-13.261, 2.0, 1.76802),
    (544.894, 2.37, None),
    (INF, 1.0, 1.51633),
    (INF, 1.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11927723B2/example-6")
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
