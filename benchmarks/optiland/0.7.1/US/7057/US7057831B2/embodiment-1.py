"""US7057831B2/embodiment-1: telephoto lens, 16 elements, 391.93 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 391.93 / 4.12

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-2.717293, -6.524983e-09, -6.404411e-13, 6.251491e-17, 1.220879e-19),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (122.617, 9.71, (1.86723, 42.2)),  # 1
    (661.755, 0.2, (1.57159, 13.5)),
    (406.479, 6.11, (1.487, 70.4)),
    (-661.862, 0.15, None),
    (79.912, 10.07, (1.487, 70.4)),  # 5
    (249.946, 5.36, None),
    (-3949.515, 4.0, (1.86922, 30.5)),
    (111.753, 0.15, None),
    (62.093, 10.24, (1.487, 70.4)),
    (226.601, 3.77, None),  # 10
    (52.863, 5.3, (1.88015, 37.1)),
    (37.793, 22.65, None),
    (219.518, 1.8, (1.43384, 95.1)),
    (73.014, 27.79, None),
    (INF, 12.76, None),  # 15: stop
    (91.128, 1.3, (1.85, 23)),
    (28.601, 4.87, (1.56522, 42.2)),
    (-374.421, 0.3, None),
    (74.227, 4.34, (1.80488, 24.2)),
    (-53.74, 1.3, (1.885, 41)),  # 20
    (37.108, 3.12, None),
    (-85.901, 1.3, (1.85887, 42.7)),
    (115.41, 1.6, None),
    (85.205, 5.77, (1.68713, 29.3)),
    (-31.635, 1.4, (1.885, 41)),  # 25
    (-168.381, 20.24, None),
    (108.004, 6.92, (1.502, 61.5)),
    (-72.792, 1.0, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 62.3311, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7057831B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
