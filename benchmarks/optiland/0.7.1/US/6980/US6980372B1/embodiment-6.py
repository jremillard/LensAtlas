"""Compact camera lens of three plastic lenses, f/3.4, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1784, -0.3272, 13.38, -370.2, 5659.0),
    2: (10.98, 2.983, -21.62, 7146.0, -341700.0),
    5: (0.4747, 4.033, -768.1, 57750.0, -2042000.0),
    6: (-0.2898, 8.951, -22.04, 5.668, -819.5),
    7: (28.93, 0.5449, 0.9807, -9.957, 1.731),
    8: (-14.98, -5.362, 21.38, -44.49, 72.15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.29, 0.273, 1.525),  # 1
    (0.777, 0.0147, None),
    (INF, 0.0082, None),
    (INF, 0.0539, None),
    (-0.33, 0.2484, 1.583),  # 5
    (-0.448, 0.036, None),
    (2.623, 0.1969, 1.525),
    (1.602, 0.0769, None),
    (INF, 0.0985, 1.5),
    (INF, 0.1969, None),  # 10
    (INF, -0.002844107, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980372B1/embodiment-6")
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
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
