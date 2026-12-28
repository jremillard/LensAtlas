"""US8068289B2/example-3: zoom lens, 13 elements, 48.85 to 77 mm, f/2.5 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d11, d14, d18, d27
    1: (48.85, 2.5, 38.51, 9.62, 0.76, 10.9, 14.483986),
    2: (62.7, 2.85, 21.05, 12.27, 7.11, 19.35, 14.489069),
    3: (77.0, 3.2, 7.8, 12.56, 18.6, 20.83, 14.488494),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.603718, 2.23798e-07, -1.1333e-09, 3.04999e-12),
    17: (0.00193656, 1.30289e-07, -1.61419e-09, 5.48305e-12),
}  # fmt: skip


def rows(d8, d11, d14, d18, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (145.968, 9.4, (1.8044, 39.6)),  # 1
        (-1917.291, 0.25, None),
        (66.996, 4.0, (1.48749, 70.2)),
        (33.183, 15.04, None),
        (-101.584, 2.5, (1.48749, 70.2)),  # 5
        (36.013, 6.32, None),
        (50.072, 4.5, (1.60562, 43.7)),
        (129.707, d8, None),
        (83.077, 4.4, (1.64, 60.1)),
        (-128.042, 7.0, None),  # 10
        (INF, d11, None),  # 11: stop
        (-253.928, 7.3, (1.7725, 49.6)),
        (-34.913, 2.2, (1.74077, 27.8)),
        (-104.388, d14, None),
        (94.595, 5.45, (1.834, 37.2)),  # 15
        (-138.906, 1.69, None),
        (-64.95, 1.8, (1.62004, 36.3)),
        (53.965, d18, None),
        (-57.656, 3.0, (1.84666, 23.8)),
        (102.653, 11.3, (1.48749, 70.2)),  # 20
        (-62.527, 0.25, None),
        (-2569.051, 6.1, (1.788, 47.4)),
        (-97.611, 0.25, None),
        (99.183, 10.4, (1.77071, 23)),
        (-212.253, 5.0, None),  # 25
        (INF, 46.25, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8068289B2/example-3")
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
