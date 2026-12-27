"""US12411312B2/embodiment-10: miniature camera lens, 2 elements, 1.39 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.39 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.138, None),  # 1: stop
    (0.4622, 0.527, (1.581, 30.055)),
    (0.8817, 0.107, None),
    (INF, 0.105, None),
    (-1.123, 0.461, (1.655, 18.4)),  # 5
    (-1.8577, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.25654, 1.37546e+00, 6.48977e+00, -1.14033e+02, 2.00792e+03, -1.828e+04, 8.93033e+04, -1.7384e+05),
    3: (-19.2059, 4.93535e+00, 2.32361e+01, -2.74311e+03, 1.08056e+05, -1.98174e+06, 1.78199e+07, -5.56941e+07),
    5: (-31.8249, -5.99261e+00, -3.51464e+01, 2.35681e+03, -8.14647e+04, 1.29913e+06, -1.03223e+07, 2.86263e+07),
    6: (-3.15162, -8.49383e-01, -3.15199e+00, -2.23302e+01, 3.73038e+02, -2.35241e+03, 6.8443e+03, -8.02406e+03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411312B2/embodiment-10")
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
