"""Projection lens for a flat computer display, 6 elements with a Fresnel lens, 255 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.5301059961, -2.595813e-07, 6.796243e-11, -1.416262e-14, 9.349121e-19),
    12: (-11773.469, 5.022582e-07, -3.281661e-11, 8.55752e-16, -7.441632e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (129.6071, 16.0, 1.696802),  # 1
    (-1345.7888, 0.12, None),
    (INF, 17.95, None),
    (-125.8204, 8.0, 1.672701),
    (169.6892, 12.96, None),  # 5
    (-3091.1859, 18.0, 1.713),
    (-101.512, 0.1, None),
    (97.217, 14.0, 1.713),
    (90.6759, 82.5, None),
    (-96.2033, 8.0, 1.491),  # 10
    (-105.8315, 123.67, None),
    (332.2063, 7.0, 1.491),
    (INF, 14.39314, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5662402A/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_fresnel"] = focal_length(build(ROWS[11:13], first=12))
print(json.dumps(out))
