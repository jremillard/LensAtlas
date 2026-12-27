"""US10698176B2/example-2: wide-angle lens, 4 elements, 3.37 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 3.37 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.0, 0.4, (1.5348, 55.7)),  # 1
    (1.842, 0.83, None),
    (-50.695, 2.61, (1.5348, 55.7)),
    (-7.741, -0.076, None),  # 4: stop
    (INF, 0.997, None),  # 5
    (2.475, 1.75, (1.5348, 55.7)),
    (-2.165, 0.079, None),
    (-3.481, 0.4, (1.6503, 21.5)),
    (21.924, 0.6, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 4.194, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.08e-02, -1.498e-03, -1.69e-03, 3.998e-04),
    4: (0.02257, -3.692e-02, 1.013e-02, -3.402e-03, 7.643e-04),
    6: (0.0, -2.456e-02, 4.517e-03, -9.884e-04, 1.009e-04),
    7: (-0.3293, 7.163e-03, 9.16e-03, -2.902e-03, 3.874e-04),
    8: (0.0, -3.772e-02, 2.307e-02, -6.6e-03, 7.088e-04),
    9: (0.0, -2.508e-02, 1.272e-02, -2.944e-03, 2.822e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698176B2/example-2")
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
