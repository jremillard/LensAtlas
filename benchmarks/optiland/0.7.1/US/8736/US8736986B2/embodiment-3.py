"""US8736986B2/embodiment-3: miniature camera lens, 2 elements, 2.66 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.66 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.073, None),  # 1: stop
    (1.344, 1.04, (1.544, 55.9)),
    (-10.862, 0.514, None),
    (28.71, 0.933, (1.64, 23.3)),
    (2.032, 0.2, None),  # 5
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.214, -5.1365e-02, -1.6723e-01, -2.9197e-01, 4.9325e-01, -5.372e-01, 0.0),
    2: (-2.1866, -2.1322e-01, 3.4377e+00, -2.0173e+01, 5.1391e+01, -4.4781e+01, 2.1878e-03),
    3: (-30.0, -3.2361e-01, 6.9639e-01, -2.5046e+00, 2.9469e+00, -1.5102e+00, 0.0),
    4: (30.0, -5.7823e-01, -8.7973e-01, 8.934e+00, -4.4576e+01, 9.7113e+01, -8.8882e+01),
    5: (-5.9694, -2.3683e-01, 2.1074e-01, -2.1459e-01, 1.3497e-01, -5.2349e-02, 9.2034e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736986B2/embodiment-3")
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
