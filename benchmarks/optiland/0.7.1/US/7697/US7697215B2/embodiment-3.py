"""US7697215B2/embodiment-3: zoom lens, 7 elements, 5.95 to 17.35 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16; F/4 is assumed, no result depends on it
    1: (5.95, 4.0, 13.936, 4.456, 3.653, 1.12312),
    2: (10.04, 4.0, 5.938, 9.702, 3.175, 1.126495),
    3: (17.35, 4.0, 1.417, 18.884, 1.523, 1.111465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.58025, -6.08937e-05, 2.71922e-06, -2.04421e-07, 2.41794e-09),
    6: (-0.459131, 8.20384e-05, -1.42292e-06, 7.67524e-07, -2.13672e-08),
    13: (0.0, -1.88297e-04, 2.18481e-05, -1.33504e-06, 3.12118e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (41.644, 1.35, (1.75016, 45.05)),  # 1
        (4.924, 1.7, None),
        (8.464, 1.35, (1.84666, 23.78)),
        (18.924, d4, None),  # 4: stop
        (INF, 0.9, None),  # 5
        (5.113, 1.25, (1.80431, 40.87)),
        (9.677, 0.3, None),
        (7.409, 1.0, (1.72916, 54.66)),
        (19.573, 0.5, (1.84666, 23.78)),
        (4.303, 0.5, None),  # 10
        (18.981, 0.8, (1.7725, 49.65)),
        (-20.696, d12, None),
        (14.734, 1.45, (1.66547, 55.18)),
        (INF, d14, None),
        (INF, 2.04, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7697215B2/embodiment-3")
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
