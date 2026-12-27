"""US12352934B2/embodiment-2: miniature camera lens, 2 elements, 1.5 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 5000.0
STOP = 1
EPD = 1.5 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (0.53388, 0.699, (1.634, 20.4)),
    (0.6842, 0.169, None),
    (-0.8463, 0.721, (1.634, 20.4)),
    (-0.50536, 0.252, None),  # 5
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.28174e-02, -7.45498e-01, -7.62894e+00, 1.19339e+02, -4.85982e+02),
    3: (0.0, 3.20884e+00, -7.21354e+01, 2.84983e+03, -6.01165e+04, 5.35239e+05),
    4: (0.0, -2.63167e+00, -2.47388e+02, 1.03875e+04, -2.5032e+05, 1.985e+06),
    5: (0.0, 7.46907e-01, -1.64895e+01, 2.28584e+02, -1.44039e+03, 3.63308e+03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12352934B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
