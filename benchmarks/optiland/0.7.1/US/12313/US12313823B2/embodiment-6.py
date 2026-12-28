"""US12313823B2/embodiment-6: wide-angle lens, 5 elements, 0.932 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.932 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -7.975, None),  # 1: stop
    (10.97, 1.0, (1.804, 46.57)),
    (2.927, 2.177, None),
    (-2.884, 0.894, (1.5444, 56.43)),
    (2.424, 1.019, None),  # 5
    (6.359, 2.758, (1.9229, 20.88)),
    (-4.784, 0.07, None),
    (3.052, 0.842, (1.6613, 76.8)),
    (0.746, 0.0, None),
    (0.746, 1.659, (1.5444, 56.43)),  # 10
    (-1.823, 0.5, None),
    (INF, 0.4, (1.5233, 54.52)),
    (INF, 0.5, None),
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.601, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-26.361, 3.9879e-02, -1.5349e-02, 3.6604e-03, -5.9678e-04, 6.3199e-05, -3.7941e-06, 9.0933e-08),
    5: (0.6871, 1.7532e-01, -1.3827e-01, 1.3839e-01, -1.1542e-01, 5.8198e-02, -1.5011e-02, 1.4686e-03),
    8: (-6.2438, -1.1484e-02, 1.9383e-01, -1.3403e+00, 4.9301e+00, -9.874e+00, 1.0084e+01, -4.0882e+00),
    9: (-0.61996, -1.8632e-01, 6.9675e-02, -6.6477e-01, 1.5033e+00, -1.8591e+00, 1.1943e+00, -3.3261e-01),
    10: (-0.61996, -1.8632e-01, 6.9675e-02, -6.6477e-01, 1.5033e+00, -1.8591e+00, 1.1943e+00, -3.3261e-01),
    11: (-1.6836, 4.9032e-02, -1.9371e-01, 4.9821e-01, -7.0544e-01, 5.7102e-01, -2.4482e-01, 4.3333e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12313823B2/embodiment-6")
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
