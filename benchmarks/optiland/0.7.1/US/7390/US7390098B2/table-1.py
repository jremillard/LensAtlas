"""US7390098B2/table-1: camera lens, 13 elements, 9.851 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent
EPD = 9.851 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (164.134, 3.8, (1.49015, 57.2)),  # 1
    (39.178, 22.566, None),
    (-145.947, 2.0, (1.58913, 61.3)),
    (31.636, 98.0, None),
    (132.437, 3.3, (1.80609, 33.3)),  # 5
    (-716.525, 1.8, None),
    (-49.478, 1.5, (1.6968, 55.5)),
    (34.302, 5.0, (1.64769, 33.8)),
    (-133.727, 0.3, None),
    (47.032, 3.5, (1.64769, 33.8)),  # 10
    (174.892, 10.0, None),
    (INF, 14.704, None),  # 12: stop
    (105.245, 1.5, (1.80609, 33.3)),
    (46.491, 2.0, None),
    (931.813, 4.0, (1.5168, 64.2)),  # 15
    (-71.322, 0.3, None),
    (54.736, 7.5, (1.497, 81.6)),
    (-33.119, 1.5, (1.80609, 33.3)),
    (70.96, 1.2, None),
    (88.324, 4.3, (1.497, 81.6)),  # 20
    (-73.673, 0.3, None),
    (68.948, 7.7, (1.497, 81.6)),
    (-60.557, 40.0, None),
    (75.5, 5.0, (1.834, 37.3)),
    (INF, 16.41, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-138.5827, 3.39809e-06, -4.79187e-10, -7.64881e-14, 6.8021e-17),
    2: (-0.73495, -3.42123e-06, 6.95073e-09, -6.21352e-12, 1.43583e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7390098B2/table-1")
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
