"""Viewfinder with real image. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.00074, -1.2268e-06),
    6: (0.0, -9.1e-05, -9.69e-07),
    8: (0.0, -0.0001408, -1.359e-06),
    11: (0.0, 0.0001408, 1.359e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.466, 4.0, 1.49176),  # 1
    (-9.545, 45.98, None),
    (18.2, 3.5, 1.6968),
    (-9.164, 1.6, 1.76182),
    (-32.17, 2.46, None),  # 5
    (9.02, 3.0, 1.49176),
    (8.0, 36.16, None),
    (-18.723, 3.5, 1.49176),
    (-8.747, 0.5, None),
    (8.747, 3.5, 1.49176),  # 10
    (18.723, 18.36, None),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5936775A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_II"] = focal_length(build(ROWS[2:7], first=3))
print(json.dumps(out))
