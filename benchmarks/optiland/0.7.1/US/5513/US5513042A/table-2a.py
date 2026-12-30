"""Camera lens with room for a converter, 30 mm f/3.6, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9
    1: (14.59037,),
    2: (17.77694,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.2065, -0.0001214, -1.374e-05, 7.152e-07, -2.525e-08),
}  # fmt: skip


def rows(d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (9.126, 1.616, 1.734),  # 1
        (16.489, 1.04, None),
        (-21.617, 0.815, 1.84666),
        (95.464, 1.489, None),
        (28.794, 1.69, 1.8045),  # 5
        (-23.816, 0.5, None),
        (INF, 6.798, None),
        (-5.723, 1.678, 1.49154),
        (-9.546, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513042A/table-2a")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
