"""US10401593B2/example-2: camera lens, 9 elements, 12.002 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 12.002 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.25388, 3.0, (1.51999, 64.23)),  # 1
    (9.43714, 2.278, None),
    (20.37355, 2.126, (1.58313, 59.42)),
    (8.15496, 5.284, None),
    (24.96303, 4.552, (1.85001, 43)),  # 5
    (-16.62318, 1.01, (1.72822, 28.59)),
    (-65.60211, 8.0, None),
    (INF, 2.5, None),  # 8: stop
    (26.07073, 3.65, (1.84999, 43)),
    (-67.13297, 1.742, None),  # 10
    (104.2168, 1.0, (1.62966, 35.03)),
    (12.90869, 1.479, None),
    (INF, 4.417, (1.618, 63.33)),
    (-8.52855, 1.0, (1.85001, 22.5)),
    (-17.95176, 0.1, None),  # 15
    (33.78051, 2.87, (1.85001, 43)),
    (-75.25912, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 8.094, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    4: (0.0, -1.3877788e-18, -4.7679435e-04, 4.1230958e-04, -2.2053568e-04, 3.9608592e-05, 6.6325205e-06, -3.4581194e-06, 1.2937775e-07, 1.1466528e-07, -1.1972444e-08, -2.0267559e-09, 3.0383946e-10, 2.0106321e-11, -3.8615337e-12, -1.0591085e-13, 2.4952229e-14, 2.3109395e-16, -6.5102833e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10401593B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
