"""Camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.772, 3.51e-06, 4.83e-08, 0.0, 0.0),
    9: (-3.47, 2.82e-05, -1.04e-08, 0.0, 0.0),
    15: (0.0, 1.33e-05, -4.56e-07, 2.63e-10, -4.37e-12),
    16: (0.0, 1.04e-05, -6.41e-07, 1.66e-10, 2.85e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.328, 2.598, 1.773),  # 1
    (15.264, 9.725, None),
    (500.0, 2.5, 1.835),
    (20.273, 21.609, None),
    (49.06, 4.691, 1.804),  # 5
    (-85.802, 10.081, None),
    (INF, 6.266, None),
    (20.279, 6.546, 1.497),
    (-36.788, 4.915, None),
    (-302.321, 2.5, 1.808),  # 10
    (17.125, 1.521, None),
    (22.18, 6.392, 1.593),
    (-37.145, 11.003, None),
    (-53.514, 3.05, 1.756),
    (-120.0, 0.5, None),  # 15
    (INF, 1.1, 1.517),
    (INF, 0.5, None),
    (INF, 1.1, 1.517),
    (INF, 3.39, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12072554B2/table-5")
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
