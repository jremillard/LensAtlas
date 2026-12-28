"""US7239457B2/embodiment-2: wide-angle lens, 6 elements, 3.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.5 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (300.0, 1.1, (1.768, 49.2)),  # 1
    (3.74, 2.6, None),
    (INF, 6.2, (1.7521, 25.1)),
    (INF, 0.45, None),
    (14.1, 2.0, (1.8467, 23.8)),  # 5
    (-67.8, 2.5, None),
    (INF, 0.55, None),  # 7: stop
    (11.81, 3.0, (1.7292, 54.7)),
    (-4.04, 0.85, (1.8052, 25.5)),
    (-17.93, 3.9, None),  # 10
    (25.39, 2.5, (1.64, 60.2)),
    (-6.0, 0.9, (1.7308, 40.5)),
    (-9.533, 1.5, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 1.406328, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.56, 1.514e-03, -1.7609e-06, -6.5764e-07, 3.1315e-08),
    13: (0.0, 1.791e-03, 5e-06, 1.5e-06, -2.5109e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7239457B2/embodiment-2")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
