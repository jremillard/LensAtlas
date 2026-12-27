"""US10007086B2/embodiment-6: wide-angle lens, 8 elements, 2.21 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.21 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.714, 0.8, (1.544, 55.9)),  # 1
    (1.953, 1.932, None),
    (10.671, 0.6, (1.806, 40.6)),
    (2.568, 0.275, None),
    (3.186, 2.933, (1.923, 20.9)),  # 5
    (7.374, 0.208, None),
    (INF, 0.1, None),  # 7: stop
    (5.655, 3.952, (1.729, 54.5)),
    (-3.121, 0.092, None),
    (-2.904, 0.6, (1.959, 17.5)),  # 10
    (-6.327, 0.1, None),
    (21.8, 1.594, (1.806, 40.6)),
    (-15.129, 0.1, None),
    (21.192, 1.497, (1.729, 54.5)),
    (-20.487, 0.1, None),  # 15
    (6.522, 0.918, (1.544, 55.9)),
    (46.605, 1.5, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.002, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.23855, 4.3117e-04, -3.4852e-05, -4.7295e-07, 3.1645e-08, -5.8589e-10),
    2: (-0.68821, 2.2987e-03, 2.1671e-04, -2.7854e-06, -1.4195e-05, -1.3224e-16),
    16: (-1.5379, -4.2532e-03, 2.0428e-04, -8.467e-06, -2.0028e-06, -1.0912e-07),
    17: (-98.984, -2.2967e-03, 9.5647e-05, 7.3793e-05, -1.3764e-05, 4.8879e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007086B2/embodiment-6")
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
