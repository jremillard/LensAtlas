"""US10302907B2/example-3: camera lens, 4 elements, 7.94 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.94 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.2875, 3.3, (1.88154, 31.31)),  # 1
    (INF, 0.46, None),
    (-3.9756, 0.8, (1.61351, 23.61)),
    (3.3376, 0.4, None),
    (INF, 0.15, None),  # 5: stop
    (5.2917, 2.8, (1.52316, 55.44)),
    (-7.524, 0.2, None),
    (4.2916, 2.3, (1.52316, 55.44)),
    (INF, 0.05, None),
    (INF, 1.0, (1.50992, 64.2)),  # 10
    (INF, 3.7346, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 9.6062352e-03, -2.050126e-04, 0.0),
    4: (0.0, -2.0353103e-03, 1.4977116e-03, 0.0),
    6: (0.0, -2.6173672e-03, 2.1443417e-04, 1.327489e-04),
    7: (0.0, -1.1121173e-03, -6.6522439e-04, 8.0252536e-05),
    8: (0.0, -3.2497701e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10302907B2/example-3")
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
