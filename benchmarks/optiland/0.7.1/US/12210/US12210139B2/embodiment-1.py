"""US12210139B2/embodiment-1: wide-angle lens, 10 elements, 6.04 mm, f/1.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.04 / 1.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.1884, 0.7, (1.693, 53.2)),  # 1
    (5.3131, 1.604, None),
    (155.6026, 2.949, (1.923, 18.9)),
    (-21.6124, -0.089, None),
    (INF, 0.492, None),  # 5: stop
    (-7.6921, 1.2, (1.834, 37.2)),
    (13.5364, 0.005, (1.514, 38.8)),
    (13.5364, 3.607, (1.729, 54.7)),
    (-7.9517, 0.863, None),
    (INF, -0.763, None),  # 10
    (14.3764, 4.244, (1.693, 53.2)),
    (-9.7114, 0.1, None),
    (31.9435, 3.27, (1.729, 54.7)),
    (-10.4071, 0.005, (1.514, 38.8)),
    (-10.4071, 0.7, (1.785, 25.7)),  # 15
    (8.5669, 2.806, None),
    (10.8846, 5.149, (1.729, 54.7)),
    (67.0942, 1.5, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 0.536, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-18.7029, 1.95341e-03, -1.56216e-04, 7.99575e-06, -1.97156e-07, 1.67758e-09),
    2: (-1.0592, 3.76529e-03, -1.80436e-06, -8.39719e-06, 1.27215e-06, 1.10073e-08),
    11: (1.79495, -3.00656e-04, 2.48135e-06, -1.14612e-07, 2.64634e-09, -1.19775e-11),
    12: (0.168125, 1.73935e-04, 1.03669e-06, 5.79044e-08, -2.28915e-09, 5.09656e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 11, 7: 13, 9: 15, 10: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210139B2/embodiment-1")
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
