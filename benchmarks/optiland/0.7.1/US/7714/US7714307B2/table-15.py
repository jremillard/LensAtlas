"""Mirror lens for extreme ultraviolet lithography, 6 mirrors, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.013  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 629.76  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -8.10492e-10, -2.12812e-15, 2.00734e-20, -2.91712e-25),
    2: (-1.0, 2.52722e-08, 1.84295e-12, 7.68723e-17, 1.92816e-20),
    3: (-1.0, 3.89102e-11, -1.20482e-15, 1.71841e-20, -1.06109e-25),
    4: (-1.0, -8.80709e-10, 4.5218e-14, -8.11355e-19, 5.09977e-24),
    5: (-1.0, 4.19699e-08, 1.54006e-12, 5.41277e-17, 6.47025e-21),
    6: (-1.0, 2.41059e-09, 8.97226e-15, 4.12952e-20, 2.8001e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-502.31, -192.98, "mirror"),  # 1
    (-443.57, 496.91, "mirror"),
    (-1194.91, -590.2, "mirror"),
    (1174.92, 638.2, "mirror"),
    (252.84, -304.93, "mirror"),  # 5
    (379.33, 353.24, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7714307B2/table-15")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
