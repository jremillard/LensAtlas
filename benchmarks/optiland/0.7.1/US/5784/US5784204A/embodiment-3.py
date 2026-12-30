"""Zoom viewfinder, angular magnification 0.305 to 0.535. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (5.973, 2.076, 4.34),
    2: (2.427, 7.353, 2.551),
    3: (0.8, 10.606, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.5674809254, -0.0009062392257513, 3.696955047015e-05, -2.717427325575e-06, 6.40075723323e-08),
    6: (-6.5443932084, -0.0009594690874559, 2.3377605906e-05, 2.862749166846e-07, 1.495605052993e-08),
    16: (-9.2058469713, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (75.109, 0.8, 1.49176),  # 1
        (13.995, d2, None),
        (9.214, 2.4, 1.49176),
        (-12.697, d4, None),
        (INF, 1.86, 1.49176),  # 5
        (-6.629, d6, None),
        (-7.0, 1.0, 1.49176),
        (-7.93, 0.8, None),
        (INF, 0.75, 1.5168),
        (INF, 0.55, 1.5168),  # 10
        (INF, 0.95, None),
        (INF, 27.2, 1.49176),
        (INF, 0.2, 1.5168),
        (INF, 3.3, None),
        (INF, 0.0, None),  # 15
        (26.562, 4.0, 1.49176),
        (-21.06, 0.0, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5784204A/embodiment-3")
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
table = rows(*POSITIONS[1])
out["f_1"] = focal_length(build(table[0:2], first=1))
print(json.dumps(out))
