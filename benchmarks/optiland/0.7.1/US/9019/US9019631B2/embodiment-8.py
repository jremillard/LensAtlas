"""US9019631B2/embodiment-8: miniature camera lens, 2 elements, 3.66 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.212, None),  # 1: stop
    (1.033, 0.619, (1.632, 63.8)),
    (2.458, 0.695, None),
    (-2.335, 1.485, (1.65, 21.4)),
    (19.508, 0.3, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.51544, 3.1103e-02, 3.2948e-01, -1.4653e+00, 3.4686e+00, -2.9986e+00, 0.0),
    3: (-1.0, 5.3334e-02, -1.9822e-01, 9.3872e-01, -2.0621e+00, 7.943e-01, 0.0),
    4: (4.425, -3.8492e-01, 9.3054e-01, -1.0576e+01, 3.6352e+01, -5.6645e+01, 0.0),
    5: (11.645, -8.8844e-02, 6.9306e-02, -7.7677e-02, 4.2837e-02, -1.3447e-02, 1.8681e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019631B2/embodiment-8")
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
