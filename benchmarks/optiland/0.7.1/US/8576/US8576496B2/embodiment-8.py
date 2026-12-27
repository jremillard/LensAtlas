"""US8576496B2/embodiment-8: miniature camera lens, 2 elements, 2.43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.43 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.006, None),  # 1: stop
    (2.458, 0.796, (1.544, 55.9)),
    (-1.639, 0.721, None),
    (-74.627, 0.72, (1.64, 23.3)),
    (1.877, 0.3, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.323, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.797, -3.2687e-01, 3.5113e+00, -2.9725e+01, 8.2869e+01, -4.4782e+01, 0.0),
    3: (-0.43078, -2.5238e-01, -2.0167e-01, -8.6482e-01, 1.2902e+00, -1.5103e+00, 0.0),
    4: (-100.0, -6.5439e-01, -4.5406e-01, 7.0484e+00, -4.1735e+01, 9.6632e+01, -8.6371e+01),
    5: (-0.25348, -3.6082e-01, 2.4892e-01, -2.1386e-01, 1.366e-01, -5.388e-02, 8.7737e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576496B2/embodiment-8")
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
