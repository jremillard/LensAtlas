"""Camera lens with room for a converter, 29.2 mm f/3.6, f/3.6. Optiland 0.7.1.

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
    1: (13.41373,),
    2: (16.4332,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.1269, 4.823e-06, -7.972e-06, 4.476e-07, -9.964e-09),
    9: (-0.00632, 4.925e-06, 6.883e-08, 1.205e-10, -4.261e-11),
}  # fmt: skip


def rows(d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (9.2903, 2.07, 1.734),  # 1
        (19.7036, 0.85, None),
        (-24.949, 0.8, 1.84666),
        (38.5, 1.54, None),
        (28.794, 1.69, 1.8045),  # 5
        (-24.031, 0.5, None),
        (INF, 7.25, None),
        (-5.356, 0.8, 1.49154),
        (-8.271, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513042A/table-4a")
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
