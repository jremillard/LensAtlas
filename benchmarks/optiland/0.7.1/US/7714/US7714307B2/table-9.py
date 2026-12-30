"""Mirror lens for extreme ultraviolet lithography, 8 mirrors, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.0134  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 500.8243  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -4.7933e-09, 4.1498e-14, -1.4112e-19, -9.3179e-24, 1.9103e-28),
    2: (-1.0, -9.7923e-09, 1.3794e-12, 1.3993e-16, 9.7324e-20, 0.0),
    3: (-1.0, -3.0962e-09, -8.41e-16, -3.9728e-20, -8.281e-25, 1.0759e-29),
    4: (-1.0, -4.1446e-09, 2.2188e-14, -4.1285e-18, 1.162e-22, -2.0614e-27),
    5: (-1.0, -1.6868e-09, 9.5153e-15, -1.2393e-19, 5.0798e-25, 0.0),
    6: (-1.0, -7.4658e-09, -2.3282e-13, 9.6627e-18, -3.0365e-22, 3.4264e-27),
    7: (-1.0, 9.0763e-08, -2.0467e-12, 3.3919e-16, 1.1278e-20, -5.5313e-25),
    8: (-1.0, 5.7961e-09, 3.9097e-14, 3.3856e-19, 2.477e-24, 5.5432e-29),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-412.8448, -145.5591, "mirror"),  # 1
    (-207.5412, 205.9176, "mirror"),
    (-600.5993, -318.9442, "mirror"),
    (-68944.0, 610.0009, "mirror"),
    (-708.809, -228.2049, "mirror"),  # 5
    (-1785.61, 244.5, "mirror"),
    (279.5399, -229.519, "mirror"),
    (284.0269, 250.0008, "mirror"),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7714307B2/table-9")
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
