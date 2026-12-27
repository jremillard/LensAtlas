"""US8432622B2/embodiment-8: wide-angle lens, 4 elements, 2.15 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.15 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-26.3946, 1.192, (1.53, 55.8)),  # 1
    (4.2581, 2.251, None),
    (INF, 0.219, None),  # 3: stop
    (-11.4447, 2.0, (1.53, 55.8)),
    (-0.83717, 0.364, None),  # 5
    (-5.324, 0.5, (1.634, 23.8)),
    (1.14208, 0.283, None),
    (5.3393, 2.042, (1.53, 55.8)),
    (-1.57116, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),  # 10
    (INF, 0.644, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-20.0, 1.13542e-02, -6.61062e-04, 1.78965e-05, -2.96797e-07),
    2: (3.0, 9.95189e-03, 2.94697e-03, -3.46254e-04, -1.86235e-04),
    4: (3.0, -8.92555e-02, 6.02578e-02, -2.59106e-01, 1.70551e-01),
    5: (-2.50112, -8.17578e-02, 8.1979e-03, -2.47377e-03, -1.91276e-03),
    6: (-20.0, -3.22492e-02, 5.56022e-04, 2.01451e-03, -1.54148e-04),
    7: (-6.4351, -1.15179e-02, 3.95529e-03, -9.20852e-04, 3.51251e-05),
    8: (1.39354, 9.54218e-03, -2.34703e-03, 2.02828e-04, 1.50457e-05),
    9: (-1.02822, 2.77301e-02, -6.30725e-03, 1.32246e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432622B2/embodiment-8")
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
