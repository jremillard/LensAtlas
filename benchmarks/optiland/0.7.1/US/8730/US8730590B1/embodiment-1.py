"""US8730590B1/embodiment-1: infrared lens, 4 elements, 1.5 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.83  # um
STOP = 3
EPD = 1.5 / 1.65

ROWS = [  # radius, thickness, index at the wavelength
    (1.53, 0.504, 1.537),  # 1
    (2.048, 0.161, None),
    (INF, 0.051, None),  # 3: stop
    (-17.732, 0.512, 1.537),
    (-1.435, 0.179, None),  # 5
    (-0.591, 0.411, 1.537),
    (-0.628, 0.03, None),
    (0.636, 0.384, 1.527),
    (0.651, 0.45, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.6674, 2.3974e-01, -5.3629e-02, 3.7702e-01, 2.1555e-02, 0.0, 0.0, 0.0),
    2: (-39.48, 9.3996e-01, -9.9996e-01, 5.6491e-01, -3.2878e+00, -5.6546e-01, -2.7286e-08, 0.0),
    4: (10.0, -1.8239e-01, -3.2549e+00, 3.4439e+01, -1.7347e+02, 9.1096e-09, 0.0, 0.0),
    5: (2.1667, -1.1276e-01, -7.2176e-01, 2.2253e+00, -5.445e+00, -9.8838e+00, 7.1686e-09, 0.0),
    6: (-8.746, -2.7784e+00, 1.1358e+01, -4.6915e+01, 1.0615e+02, -8.217e+01, 1.7194e+00, 0.0),
    7: (-0.47129, -1.6105e-01, -2.9268e+00, 2.7038e+01, -9.7634e+01, 1.5974e+02, -9.0349e+01, 0.0),
    8: (-7.1013, 6.4124e-01, -3.3477e+00, 8.1006e+00, -1.1641e+01, 9.7582e+00, -4.3966e+00, 8.1711e-01),
    9: (-3.483, -3.3218e-02, -7.8089e-01, 1.9548e+00, -2.5335e+00, 1.8055e+00, -6.6973e-01, 1.0018e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8730590B1/embodiment-1")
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
