"""US8755132B2/example-3: camera lens, 6 elements, 14.28 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 14.28 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.125, 1.163, (1.48749, 70.23)),  # 1
    (8.645, 8.712, None),
    (28.299, 2.849, (1.834, 37.16)),
    (-12.755, 0.646, (1.60342, 38.03)),
    (3198.434, 1.28, None),  # 5
    (INF, 5.653, None),  # 6: stop
    (-11.281, 0.814, (1.75211, 25.05)),
    (28.071, 4.847, (1.72916, 54.68)),
    (-12.025, 0.15, None),
    (53.589, 2.201, (1.85135, 40.1)),  # 10
    (-50.041, 15.424, None),
    (INF, 4.082, (1.51633, 64.14)),
    (INF, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-17.806, -2.4032e-05, -5.2713e-07, 7.6589e-09),
    11: (-5.5958, -9.0088e-06, -5.2842e-07, 7.8952e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8755132B2/example-3")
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
