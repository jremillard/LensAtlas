"""Lithography lens with six mirrors for extreme ultraviolet light, NA 0.2. Optiland 0.7.1.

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
DISTANCE = 443.7069  # of the object

ASPHERES = {  # surface: K, A6, A8
    1: (-58.23884, 2.14093e-15, 2.29498e-20),
    2: (-4.160335, 1.54696e-15, 8.15622e-21),
    3: (-2.136423, -1.78563e-16, 3.45455e-20),
    5: (2.909987, 7.90123e-13, 7.04899e-17),
    6: (0.062534, 2.79526e-16, 7.00741e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2834.4671201814, -358.4667, "mirror"),  # 1
    (1020.7102101642, 749.0147, "mirror"),
    (848.4426834545, -494.6729, "mirror"),
    (804.1041475692, 890.676, "mirror"),
    (295.1315106011, -281.6969, "mirror"),  # 5
    (358.8602598148, 341.701, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985210B2/table-11")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
