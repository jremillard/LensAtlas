"""US11467376B2/embodiment-8: telephoto lens, 3 elements, 30.12 mm, f/3.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 30.12 / 3.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.171, None),  # 1: stop
    (7.163, 1.683, (1.804, 46.6)),
    (23.358, 0.021, None),
    (12.137, 1.371, (1.847, 23.8)),
    (6.152, 1.33, None),  # 5
    (-11.455, 0.844, (1.566, 37.4)),
    (-12.227, -0.127, None),
    (INF, 5.127, None),
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 8.815, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.0, -2.7083e-04, 4.0677e-05, 1.9472e-05, -4.5093e-06, 5.9027e-07, -4.1159e-08, 1.166e-09),
    7: (0.0, 2.3203e-04, 2.0983e-05, 2.8254e-05, -6.4932e-06, 8.5366e-07, -5.9049e-08, 1.6634e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11467376B2/embodiment-8")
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
