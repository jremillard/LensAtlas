"""US9146379B2/example-4: miniature camera lens, 3 elements, 2.36 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.36 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.103, 0.421, (1.5346, 56.1)),  # 1: stop
    (2.288, 0.203, None),
    (12.148, 0.214, (1.5346, 56.1)),
    (-8.263, 0.392, None),
    (2.016, 0.813, (1.5346, 56.1)),  # 5
    (1.676, 0.12, None),
    (INF, 0.15, (1.5168, 64.2)),
    (INF, 0.575, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.992e-02, 9.329e-01, -3.45e+00, -1.902e+01, 8.701e+01, 2.025e+02, -9.578e+02),
    2: (0.0, -6.031e-02, -7.697e-01, 5.66e+00, -2.021e+01, -1.38e+01, 1.796e+02, -2.707e+02),
    3: (0.0, -8.04e-01, 3.23e+00, -1.525e+01, 4.186e+01, -2.982e+01, -3.583e+01, 1.991e+01),
    4: (0.0, -8.988e-01, 2.515e+00, -6.756e+00, 1.153e+01, 9.1e-01, 9.309e+00, -2.823e+01),
    5: (0.0, -6.456e-01, 3.312e-01, -2.788e-01, -1.626e-01, 3.563e-01, 3.461e-02, -7.458e-02),
    6: (0.0, -2.693e-01, 5.211e-02, 1.488e-02, -1.423e-02, -5.019e-03, 5.366e-03, -1.09e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9146379B2/example-4")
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
