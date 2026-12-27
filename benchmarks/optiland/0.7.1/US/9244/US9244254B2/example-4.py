"""US9244254B2/example-4: miniature camera lens, 3 elements, 2.53 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.53 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.03, 0.411, (1.5346, 56.1)),  # 1: stop
    (1.943, 0.271, None),
    (34.804, 0.25, (1.5438, 55.6)),
    (-22.62, 0.374, None),
    (1.761, 0.872, (1.5346, 56.1)),  # 5
    (1.707, 0.12, None),
    (INF, 0.15, (1.5168, 64.2)),
    (INF, 0.607, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.408e-02, 7.889e-01, -3.881e+00, -1.795e+01, 8.232e+01, 3.127e+02, -1.189e+03),
    2: (0.0, -1.966e-02, 2.825e-01, 3.307e+00, -1.174e+01, -2.719e+01, 1.322e+02, -8.942e+01),
    3: (0.0, -9.018e-01, 4.135e+00, -1.706e+01, 3.533e+01, -2.052e+01, 1.076e+01, -6.001e+01),
    4: (0.0, -1.068e+00, 2.993e+00, -7.375e+00, 1.014e+01, -2.235e+00, 1.786e+00, -4.567e+00),
    5: (0.0, -6.657e-01, 3.202e-01, -1.582e-01, -2.109e-01, 3.145e-01, 2.067e-02, -7.033e-02),
    6: (0.0, -2.519e-01, 1.75e-02, 3.163e-02, -1.182e-02, -7.73e-03, 5.276e-03, -8.944e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244254B2/example-4")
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
