"""Projection television lens, 8 lenses, f = 225.36 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.736694, -7.91112e-09, 2.87087e-12, 4.96284e-16, -3.91706e-20),
    4: (-5.0, 2.83023e-08, 3.30232e-12, 7.43532e-16, -5.32813e-20),
    12: (-5.0, -2.90845e-07, -2.16409e-11, 1.12558e-16, -2.83383e-19),
    13: (-5.0, -2.46459e-07, -2.37884e-11, 4.72641e-16, -1.17214e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (165.9064, 39.700202, 1.59149),  # 1
    (895.79799, 2.205591, None),
    (298.5053, 12.0, 1.49413),
    (447.97399, 24.895314, None),
    (-2199.11714, 7.36588, 1.62421),  # 5
    (144.77114, 31.62508, None),
    (188.38406, 42.021223, 1.59149),
    (-279.03809, 7.36588, 1.62421),
    (1266.99646, 10.580608, None),
    (278.07027, 40.0, 1.59149),  # 10
    (-339.43167, 86.683878, None),
    (-2258.5105, 14.460738, 1.49413),
    (-929.30464, 35.56828, None),
    (-120.0091, 6.388897, 1.62421),
    (INF, 15.0, 1.40186),  # 15
    (INF, 11.0, 1.53968),
    (INF, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5404246A/table-9")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
