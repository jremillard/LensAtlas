"""US12800884B2/table-1: camera lens, 3 elements, 18.532 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 18.532 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.0, 1.5, (1.535, 55.73)),  # 1
    (25.0, 1.0, None),
    (INF, 3.0, (1.717, 29.5)),
    (INF, 3.2, (1.717, 29.5)),
    (INF, 2.5, None),  # 5
    (-90.8444, 1.0, (1.544, 55.99)),
    (-6.921, 0.7, None),  # 7: stop
    (-5.3215, 1.0, (1.639, 23.49)),
    (-8.6124, 10.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 1.5386, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.404e-05, -8.8602e-07, -1.289e-08, 0.0),
    2: (0.0, 4.2349e-05, 8.1645e-07, 1.0517e-08, 0.0),
    6: (0.0, -4.7277e-05, 8.3687e-06, 1.2894e-06, -9.2948e-08),
    7: (0.0, 1.8401e-05, -1.0595e-05, -1.32e-06, 2.7045e-07),
    8: (0.0, -3.2635e-06, 1.2979e-05, 1.6545e-06, -4.161e-07),
    9: (0.0, 1.1093e-05, -7.9085e-06, -2.8644e-07, 4.7632e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 6, 3: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800884B2/table-1")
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
