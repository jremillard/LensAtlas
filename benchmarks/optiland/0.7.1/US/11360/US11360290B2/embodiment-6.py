"""US11360290B2/embodiment-6: telephoto lens, 3 elements, 3.5 mm, f/2.87. Optiland 0.7.1.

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
EPD = 3.5 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.221, None),  # 1: stop
    (0.815, 1.092, (1.536, 56.1)),
    (2.516, 0.124, None),
    (1.682, 0.235, (1.617, 23.5)),
    (0.428, 0.798, None),  # 5
    (-42.822, 0.514, (1.535, 56)),
    (-0.807, 0.527, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.16648, 1.7586e-03, 1.0849e-02, 0.0),
    3: (0.0, -4.9728e-01, 1.3688e+00, -1.0073e+01),
    4: (0.0, -3.2199e+00, 2.1591e+00, -1.4118e+01),
    5: (-1.0793, -1.9043e+00, 7.2378e+00, 0.0),
    6: (0.0, -5.0898e-02, -5.7403e-02, 0.0),
    7: (-0.1634, 3.177e-02, 1.9628e-02, 1.8346e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11360290B2/embodiment-6")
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
