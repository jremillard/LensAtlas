"""US8730590B1/embodiment-5: miniature camera lens, 4 elements, 1.85 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.85 / 1.8

ROWS = [  # radius, thickness, index
    (1.283, 0.543, 1.544),  # 1
    (3.421, 0.137, None),
    (INF, 0.121, None),  # 3: stop
    (-3.387, 0.375, 1.544),
    (-1.878, 0.197, None),  # 5
    (-0.77, 0.435, 1.544),
    (-0.739, 0.03, None),
    (0.759, 0.387, 1.544),
    (0.68, 0.5, None),
    (INF, 0.2, 1.517),  # 10
    (INF, 0.217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.0234, 3.429e-01, -1.0413e-01, -7.4084e-02, 8.5154e-01, -7.502e-01, 0.0, 0.0),
    2: (-67.6, 3.4152e-01, -7.4287e-01, 2.9089e+00, -1.0357e+01, 1.1999e+01, 0.0, 0.0),
    4: (-1.0, -4.0741e-01, 7.8106e-01, -1.5564e+01, 8.6938e+01, -2.3578e+02, 0.0, 0.0),
    5: (2.6639, -2.1095e-02, -2.1451e+00, 6.2579e+00, -8.1263e+00, -2.7365e+00, 0.0, 0.0),
    6: (-10.211, -1.3561e+00, 2.4494e+00, -1.5126e+01, 3.9498e+01, -2.8194e+01, 0.0, 0.0),
    7: (-0.25145, -1.5788e-01, -5.3703e-02, 1.5635e+00, -5.3046e+00, 7.1559e+00, 0.0, 0.0),
    8: (-7.1175, 3.8403e-01, -3.1356e+00, 8.3962e+00, -1.2305e+01, 1.0317e+01, -4.6479e+00, 8.6823e-01),
    9: (-1.3137, -7.5928e-01, 3.398e-01, 7.312e-01, -1.4883e+00, 1.1655e+00, -4.3931e-01, 6.5238e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8730590B1/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
