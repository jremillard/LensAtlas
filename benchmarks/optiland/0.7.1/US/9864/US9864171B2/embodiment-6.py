"""US9864171B2/embodiment-6: miniature camera lens, 5 elements, 7.79 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.79 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.848, 1.7, (1.544, 55.9)),  # 1
    (47.344, 0.05, None),
    (INF, 0.077, None),  # 3: stop
    (21.69, 0.2, (1.64, 23.3)),
    (2.245, 0.224, None),  # 5
    (6.29, 0.888, (1.64, 23.3)),
    (6.039, 1.042, None),
    (-57.71, 0.536, (1.535, 55.7)),
    (4.001, 0.086, None),
    (93.14, 0.956, (1.64, 23.3)),  # 10
    (-5.521, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.119, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.24146, 2.9937e-03, 1.4992e-03, 8.2004e-04, -6.5435e-04, 2.8093e-04, 0.0, 0.0),
    2: (-90.0, -9.0799e-02, 2.2405e-01, -2.25e-01, 1.0826e-01, -1.1133e-02, -6.6059e-03, 0.0),
    4: (-78.0, -2.983e-01, 9.073e-01, -1.2837e+00, 9.8686e-01, -3.7286e-01, 4.081e-02, 0.0),
    5: (-0.3739, -2.7909e-01, 9.4671e-01, -1.4e+00, 1.2547e+00, -4.6116e-01, 0.0, 0.0),
    6: (7.7944, -9.5551e-02, 3.6129e-02, 2.7223e-01, -5.8578e-01, 6.0909e-01, -2.3486e-01, 0.0),
    7: (26.069, -5.4255e-02, 1.1154e-02, 3.5788e-02, -9.48e-02, 1.1686e-01, -5.2786e-02, -6.9635e-04),
    8: (-90.0, -1.0887e-01, -5.4726e-02, 5.9165e-02, -5.1957e-03, -6.2636e-04, 5.1144e-04, 0.0),
    9: (1.8289, -1.4298e-01, 1.0078e-02, 4.3012e-02, -2.9793e-02, 1.0213e-02, -1.6152e-03, 5.0078e-05),
    10: (7.2707, -7.7586e-02, 9.7319e-02, -4.8458e-02, 1.3016e-02, -2.0309e-03, 2.2674e-04, -2.6673e-05),
    11: (-49.609, -7.1698e-02, 5.8372e-02, -2.1181e-02, 3.859e-03, -2.8851e-04, -9.8483e-06, 1.3597e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-6")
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
