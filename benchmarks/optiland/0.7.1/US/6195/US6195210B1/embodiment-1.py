"""US6195210B1/embodiment-1: zoom lens, 5 elements, 39.188 to 73.621 mm, f/4.66 to 8.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, d6, d10
    1: (39.188, 4.66, 10.49, 10.2037),
    2: (56.886, 6.76, 4.68, 27.8457),
    3: (73.621, 8.75, 1.75, 44.5585),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (14.976, 6.36154e-05, -3.23522e-07, 3.00462e-08, -3.06289e-10),
    7: (42.031, 9.08647e-05, 1.20246e-07, 1.76842e-08, -1.21194e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, (index, Abbe number)."""
    return [
        (30.899, 1.59, (1.49241, 57.66)),  # 1
        (32.414, 1.33, None),
        (298.073, 1.09, (1.58144, 40.75)),
        (9.773, 12.16, (1.51823, 58.9)),
        (-12.945, 0.62, None),  # 5
        (INF, d6, None),  # 6: stop
        (-56.016, 2.46, (1.52542, 55.78)),
        (-48.938, 6.96, None),
        (-9.995, 1.92, (1.52542, 55.78)),
        (-39.286, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6195210B1/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
