"""US12541079B2/embodiment-7: miniature camera lens, 3 elements, 1.15 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.15 / 1.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (0.9074, 0.667, (1.544, 56)),
    (-1.1884, 0.085, None),
    (-0.3838, 0.18, (1.697, 16.3)),
    (-0.4731, 0.03, None),  # 5
    (0.6461, 0.237, (1.697, 16.3)),
    (0.5355, 0.119, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-22.0873, 2.6163455e+00, -1.7300444e+01, 4.4020012e+01, 4.0552741e+01, -4.3182932e+02, 0.0, 0.0, 0.0),
    3: (0.509475, -1.8398493e+00, 7.6797301e+00, -5.3892332e+01, 3.3317225e+02, -9.2071719e+02, 8.3936675e+02, 0.0, 0.0),
    4: (-1.27382, 2.3905249e+00, -3.6243324e+00, -3.206085e+01, 4.2208744e+02, -1.7146708e+03, 3.3463884e+03, -2.8755574e+03, 0.0),
    5: (-1.96168, 1.3936833e-01, 2.4772688e+01, -2.9326453e+02, 2.0005529e+03, -8.0436554e+03, 1.7578117e+04, -1.5563005e+04, 0.0),
    6: (-3.14344, -2.6528581e+00, 2.6579062e+01, -2.8808032e+02, 1.6905968e+03, -5.8768859e+03, 1.0437276e+04, -6.9813127e+03, 0.0),
    7: (-2.11388, -3.7532343e+00, 3.323852e+01, -2.6542788e+02, 1.3256376e+03, -4.1751587e+03, 7.9887937e+03, -8.3783509e+03, 3.6521322e+03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541079B2/embodiment-7")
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
