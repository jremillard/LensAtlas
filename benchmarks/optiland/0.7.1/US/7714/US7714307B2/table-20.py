"""Mirror lens for extreme ultraviolet lithography, 6 mirrors, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.0135  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 599.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.27808e-09, -7.70834e-15, 1.08806e-19, 1.44611e-24, -1.32003e-28),
    2: (-1.0, 1.28858e-10, -3.0439e-15, -1.03997e-19, 7.79798e-25, 0.0),
    3: (-1.0, 4.99689e-09, -7.16941e-14, 2.40645e-17, -2.97337e-21, 1.48591e-25),
    4: (-1.0, -2.8319e-08, 6.48095e-13, -6.87654e-18, 2.16269e-23, 8.53426e-29),
    5: (-1.0, 1.56374e-08, 4.00468e-13, -1.32774e-18, 3.49147e-22, -2.6191e-25),
    6: (-1.0, 2.13882e-09, 7.73607e-15, 3.27542e-20, 3.54263e-25, -1.24655e-30),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-11649.62807, -420.38, "mirror"),  # 1
    (756.22, 450.22, "mirror"),
    (382.51, -397.23, "mirror"),
    (358.48, 786.6, "mirror"),
    (368.18, -328.61, "mirror"),  # 5
    (401.58, 346.62, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7714307B2/table-20")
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
