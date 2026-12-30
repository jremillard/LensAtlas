"""Camera lens, 3 elements, 5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, 0.0074240079, 0.10314786, -0.28038367, -0.093836004, 0.5618976, 0.16700731, -0.90214939),
    5: (0.0, 0.048190457, -0.026627216, 0.016146376, 0.0051990544, -0.0029898661, -0.002458555, 0.0010958537),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.484628, 1.048, 1.517),  # 1
    (3.87226, 0.2052, None),
    (INF, 0.8341, None),
    (-1.050646, 0.6998, 1.59),
    (-1.709228, 0.0808, None),  # 5
    (4.370839, 1.4786, 1.53),
    (22.94755, 1.2229, None),
    (INF, 0.406, 1.517),
    (INF, 0.025, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061695B2/example-1")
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
