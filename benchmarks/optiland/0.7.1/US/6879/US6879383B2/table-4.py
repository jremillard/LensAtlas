"""Dyson lithography lens, same size, NA 0.16, field height 80 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.404656  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 11.8723  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.00608e-10, -6.57538e-15, -6.09077e-19, 2.07002e-24),
    9: (0.0, -8.00608e-10, -6.57538e-15, -6.09077e-19, 2.07002e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.619849),  # 1
    (INF, 64.0, 1.469617),
    (-168.045, 25.0, 1.606703),
    (-257.679, 3.7677, None),
    (-244.388, 136.0, 1.550556),  # 5
    (-296.612, 829.3589, None),
    (-1155.593, -829.3589, "mirror"),
    (-296.612, -136.0, 1.550556),
    (-244.388, -3.7677, None),
    (-257.679, -25.0, 1.606703),  # 10
    (-168.045, -64.0, 1.469617),
    (INF, -80.0, 1.619849),
    (INF, -11.8723, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6879383B2/table-4")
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
