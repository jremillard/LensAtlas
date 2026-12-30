"""Camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.77738, 0.00067421, 1.392e-06, 8.2409e-07, -3.4151e-07),
    7: (0.0, 0.0050177, -0.00035934, 2.852e-05, -1.1782e-06),
    10: (1.84502, 0.0053352, -0.00067097, 5.2956e-05, -3.1954e-06),
    11: (1.0, 0.002699, 6.0612e-05, 1.638e-05, -6.4238e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.373, 3.5, 1.53996),  # 1
    (3.116, 3.32, None),
    (-6.975, 3.0, 1.804),
    (-8.529, 2.89, None),
    (INF, 0.74, None),  # 5
    (5.841, 2.9, 1.48749),
    (-5.073, 0.27, None),
    (7.25, 1.2, 1.95906),
    (4.097, 0.24, None),
    (5.803, 3.57, 1.497),  # 10
    (15.15, 3.01, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
