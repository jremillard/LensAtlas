"""US11360290B2/embodiment-5: telephoto lens, 3 elements, 3.49 mm, f/2.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.49 / 2.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (1.052, 1.1, (1.641, 19.4)),
    (-45.249, 0.03, None),
    (1.052, 0.255, (1.641, 19.4)),
    (0.398, 0.949, None),  # 5
    (-2.826, 0.666, (1.641, 19.4)),
    (-0.909, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5171, 4.0589e-02, 3.104e-02, 0.0, 0.0),
    3: (-99.0, 1.7467e-01, -5.968e-01, -2.4896e+00, 7.0244e+00),
    4: (2.6576, -1.1084e+00, -8.1632e-01, -9.8414e+00, 1.4417e+01),
    5: (-0.25492, -1.6941e+00, -1.2505e+00, -2.1087e+01, 0.0),
    6: (7.8147, -1.5488e-01, -3.3582e-01, -8.5337e-02, 0.0),
    7: (-0.5256, -8.4249e-02, -1.3833e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11360290B2/embodiment-5")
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
