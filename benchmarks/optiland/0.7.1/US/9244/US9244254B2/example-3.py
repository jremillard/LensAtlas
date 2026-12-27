"""US9244254B2/example-3: miniature camera lens, 3 elements, 2.49 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.49 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.885, 0.372, (1.5346, 56.1)),  # 1: stop
    (1.5, 0.305, None),
    (6.584, 0.311, (1.5346, 56.1)),
    (12.857, 0.316, None),
    (1.986, 0.935, (1.5312, 56)),  # 5
    (1.727, 0.12, None),
    (INF, 0.15, (1.5168, 64.2)),
    (INF, 0.46, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.102e-01, 5.464e-01, -1.97e+00, -1.466e+01, 6.107e+01, 3.134e+02, -1.11e+03),
    2: (0.0, 4.084e-02, 2.054e+00, -1.045e+00, -1.485e+01, 7.93e+00, 2.416e+02, -2.945e+02),
    3: (0.0, -8.414e-01, 4.046e+00, -1.674e+01, 3.548e+01, -2.514e+01, -2.261e+00, -1.263e+01),
    4: (0.0, -1.089e+00, 3.083e+00, -7.419e+00, 9.538e+00, -3.42e+00, 1.075e+00, -2.67e+00),
    5: (0.0, -7.161e-01, 3.426e-01, -1.711e-01, -1.885e-01, 3.494e-01, 3.349e-02, -1.004e-01),
    6: (0.0, -2.384e-01, 3.079e-03, 3.764e-02, -1.15e-02, -7.92e-03, 5.229e-03, -8.834e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244254B2/example-3")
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
