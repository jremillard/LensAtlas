"""US12352934B2/embodiment-1: telephoto lens, 2 elements, 2.69 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.69 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (0.91581, 1.22, (1.641, 19.5)),
    (1.12939, 0.237, None),
    (-1.26436, 1.36, (1.641, 19.5)),
    (-0.85917, 0.501, None),  # 5
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.18857e-03, -1.34037e-01, 4.53462e-01, -8.30254e-01, 4.73254e-01),
    3: (0.0, 4.57079e-01, -2.22219e+00, 4.8487e+01, -5.00503e+02, 1.83178e+03),
    4: (0.0, -8.38123e-01, -8.05146e+00, 1.11214e+02, -1.22438e+03, 3.84208e+03),
    5: (0.0, 1.90638e-01, -6.48769e-01, 2.80347e+00, -5.4193e+00, 4.76439e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12352934B2/embodiment-1")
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
