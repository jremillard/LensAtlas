"""US7697215B2/embodiment-4: zoom lens, 7 elements, 5.95 to 17.35 mm. Optiland 0.7.1.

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
    1: (5.95, 4.0, 13.752, 4.436, 3.519, 1.122826),
    2: (10.03, 4.0, 6.381, 10.126, 2.635, 1.119103),
    3: (17.35, 4.0, 1.498, 18.382, 1.847, 1.09834),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.568539, -2.209e-05, 1.75179e-06, -1.4048e-07, 1.50825e-09),
    6: (-0.461647, 7.53395e-05, -2.09075e-06, 7.1789e-07, -2.38277e-08),
    13: (0.0, -1.87866e-04, 2.07145e-05, -1.30562e-06, 3.21645e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (37.743, 1.22, (1.75016, 45.05)),  # 1
        (4.896, 1.7, None),
        (8.112, 1.35, (1.84666, 23.78)),
        (16.474, d4, None),  # 4: stop
        (INF, 0.9, None),  # 5
        (5.075, 1.25, (1.80431, 40.87)),
        (15.0, 0.3, None),
        (8.701, 1.0, (1.72916, 54.66)),
        (21.624, 0.4, (1.84666, 23.78)),
        (4.08, 0.5, None),  # 10
        (17.789, 1.2, (1.7725, 49.65)),
        (-27.903, d12, None),
        (16.588, 1.45, (1.66547, 55.18)),
        (-94.091, d14, None),
        (INF, 1.8, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7697215B2/embodiment-4")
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
