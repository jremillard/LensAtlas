"""US9146379B2/example-2: miniature camera lens, 3 elements, 2.33 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.33 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.099, 0.371, (1.5346, 56.1)),  # 1: stop
    (3.392, 0.271, None),
    (-17.237, 0.254, (1.5346, 56.1)),
    (-8.425, 0.289, None),
    (2.075, 0.875, (1.5346, 56.1)),  # 5
    (1.706, 0.1, None),
    (INF, 0.15, (1.5168, 64.2)),
    (INF, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.162e-01, 1.033e+00, -3.525e+00, -2.047e+01, 8.529e+01, 2.024e+02, -9.032e+02),
    2: (0.0, -8.692e-02, -8.742e-01, 5.701e+00, -1.94e+01, -1.355e+01, 1.751e+02, -2.751e+02),
    3: (0.0, -8.135e-01, 3.079e+00, -1.528e+01, 4.265e+01, -2.764e+01, -3.542e+01, -2.469e+00),
    4: (0.0, -9.811e-01, 2.564e+00, -6.637e+00, 1.153e+01, -2.754e-01, 7.934e+00, -2.627e+01),
    5: (0.0, -7.403e-01, 2.555e-01, -9.664e-02, -5.662e-02, 3.46e-01, -1.915e-02, -1.174e-01),
    6: (0.0, -2.617e-01, 3.157e-02, 2.848e-02, -1.494e-02, -5.825e-03, 5.284e-03, -1.014e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9146379B2/example-2")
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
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
