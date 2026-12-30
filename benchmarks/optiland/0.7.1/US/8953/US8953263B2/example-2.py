"""Miniature camera lens, 4 elements, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.451, 0.0264, 0.00857, -0.00145, 0.00101),
    2: (1.0, 0.119, -0.0969, 0.0561, -0.0152),
    3: (1.0, -0.223, 0.161, -6.37, 17.3),
    4: (0.451, -0.387, -0.164, -0.784, -0.671),
    5: (-1.0, -0.202, -0.189, 0.192, -0.671),
    6: (-0.85, 0.154, -0.209, -0.0235, 0.11),
    7: (-1.0, 0.823, -1.49, 1.14, -0.257),
    8: (-1.0, 0.0469, -0.114, 0.0458, -0.007),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.809, 0.813, 1.531),  # 1
    (1592.2, 0.487, None),
    (64.816, 0.558, 1.531),
    (-2.347, 0.24, None),
    (-11.603, 0.734, 1.834),  # 5
    (-0.935, 0.268, None),
    (-0.538, 0.4, 1.585),
    (-1100.0, 0.2, None),
    (INF, 0.1, 1.517),
    (INF, 0.2, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8953263B2/example-2")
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
