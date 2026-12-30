"""Camera lens, 7 elements, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.82e-05, 6.19e-07, -9.18e-10, 0.0),
    6: (0.0, -3.57e-05, 7.26e-07, 1.38e-08, 0.0),
    14: (0.0, -1.99e-05, 2.4e-08, 1.55e-10, 0.0),
    15: (0.0, 3.84e-05, 3.95e-08, 2.45e-10, 1.41e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.861, 5.933, 1.773),  # 1
    (77.49, 0.2, None),
    (14.625, 6.243, 1.785),
    (7.813, 3.028, None),
    (77.518, 1.2, 1.81),  # 5
    (16.238, 5.044, None),
    (INF, 1.682, None),
    (-22.427, 3.861, 1.729),
    (-20.533, 1.011, None),
    (29.664, 4.375, 1.804),  # 10
    (-20.091, 0.2, None),
    (-20.925, 1.2, 1.785),
    (27.008, 3.356, None),
    (27.836, 7.515, 1.67),
    (-16.968, 3.0, None),  # 15
    (INF, 0.4, 1.517),
    (INF, 3.0, None),
    (INF, 0.5, 1.517),
    (INF, 13.253, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11269160B2/table-3")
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
