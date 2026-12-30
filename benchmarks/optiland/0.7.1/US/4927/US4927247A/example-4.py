"""Optical disc lens, one aspheric element, focal length 4 mm, NA 0.5, disc cover 1.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.8  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.2385728, -0.002728734, -0.0003412453, 2.774987e-06, -1.177334e-05),
    2: (-11.63513, 0.008177931, -0.0009948354, -3.751862e-05, 5.885132e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.32, 3.0, 1.45228),  # 1
    (-4.907, 1.5529, None),
    (INF, 1.4, 1.67405),
    (INF, 0.0, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4927247A/example-4")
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
out["focus"] = focus(lens)
print(json.dumps(out))
