"""US8724239B2/embodiment-1: wide-angle lens, 3 elements, 0.81 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.81 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-19.944183, 0.293, (1.514, 56.8)),  # 1
    (0.69278, 0.581, None),
    (INF, 0.006, None),  # 3: stop
    (0.854134, 0.655, (1.544, 55.9)),
    (-0.356819, 0.05, None),  # 5
    (-2.522965, 0.241, (1.64, 23.3)),
    (0.882321, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.375, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.35508e+00, -2.86236e+00, 2.5078e+00, -8.56647e-01, 4.15395e-03),
    2: (-0.925581, 2.91498e+00, 1.46817e+01, -1.32905e+02, 3.36684e+02, 0.0),
    4: (-45.2339, 6.46404e+00, -1.19651e+02, 1.09178e+03, -4.76085e+03, 0.0),
    5: (-0.842169, 2.33769e+00, -2.43319e+01, 1.34579e+02, -3.98538e+02, 0.0),
    6: (-0.343133, -1.46792e+00, -2.02612e+01, 9.77869e+01, -3.01488e+02, -4.88777e+01),
    7: (-0.761622, -3.23715e+00, 6.8596e+00, -1.25594e+01, 1.02487e+01, 6.34447e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724239B2/embodiment-1")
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
