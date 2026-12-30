"""Viewfinder eyepiece with prism, 3 elements, f = 19.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.97  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.4048, -0.00013444, -9.8314e-07, 4.6845e-08, -6.224e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.2041, 26.9, 1.52542),  # 1
    (INF, 1.72, None),
    (14.1424, 2.4, 1.49236),
    (-23.5036, 2.5, None),
    (30.19, 1.2, 1.49236),  # 5
    (22.15, -1030.4, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7061684B2/embodiment-2")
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
out["eyepiece"] = focal_length(build(ROWS[2:6], first=3))
out["angle"] = None  # this program cannot calculate it
out["diopter"] = None  # this program cannot calculate it
print(json.dumps(out))
