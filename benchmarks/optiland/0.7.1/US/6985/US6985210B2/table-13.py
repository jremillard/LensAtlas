"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 380.3445  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.35378e-09, 5.36841e-14, -7.86902e-19, -5.07886e-24, 0.0),
    2: (0.0, 1.68187e-08, 2.0557e-12, 2.4271e-16, 5.69764e-20, 0.0),
    3: (-2.760663, 0.0, -3.55779e-15, 1.03881e-19, -3.64996e-24, 0.0),
    4: (0.019273, 0.0, 5.82746e-18, -1.77496e-22, 1.64954e-27, -6.20361e-33),
    5: (11.6888968, 0.0, -5.53902e-12, -4.32712e-16, -1.54425e-19, 0.0),
    6: (-0.002567, 0.0, -6.78955e-16, -8.39621e-21, -2.95854e-25, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1249.5626530714, -229.082, "mirror"),  # 1
    (2499.8750062497, 366.6528, "mirror"),
    (877.4700782703, -437.9153, "mirror"),
    (776.6809317064, 924.0974, "mirror"),
    (268.0914835378, -353.084, "mirror"),  # 5
    (415.9958733209, 397.084, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985210B2/table-13")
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
