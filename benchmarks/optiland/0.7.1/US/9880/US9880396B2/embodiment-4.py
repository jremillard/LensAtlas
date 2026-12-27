"""US9880396B2/embodiment-4: camera lens, 6 elements, 3.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (169.9384, 10.0, (1.565, 58)),  # 1
    (15.51325, 11.02325, None),
    (-46.3357, 3.107437, (1.565, 58)),
    (18.39906, 23.19827, None),
    (INF, 10.0, (1.607, 26.6)),  # 5
    (-32.3452, 34.62396, None),
    (INF, 2.545372, None),  # 7: stop
    (14.77181, 5.039759, (1.53, 55.8)),
    (-11.699, 0.066204, None),
    (-11.6036, 5.208305, (1.65, 21.4)),  # 10
    (-55.3321, 6.267005, None),
    (9.94388, 9.412328, (1.565, 58)),
    (18.95158, 1.2, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.487488, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (16.792694, 0.0, 0.0, 0.0, 0.0),
    8: (-0.04392, -1.27048e-06, -1.65016e-07, 8.20343e-09, -9.91702e-11),
    13: (16.605182, 5.28732e-04, -1.10341e-05, 1.21485e-06, -1.77062e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880396B2/embodiment-4")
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
