"""US10302916B2/embodiment-8: miniature camera lens, 4 elements, 3.31 mm, f/1.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.31 / 1.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.209, None),  # 1: stop
    (2.537, 0.886, (1.536, 55.9)),
    (-45.917, 0.127, None),
    (INF, 0.296, None),
    (-160.409, 0.29, (1.637, 20.4)),  # 5
    (INF, 0.607, None),
    (-0.797, 0.443, (1.597, 26)),
    (-1.032, -0.604, None),
    (INF, 0.663, None),
    (1.545, 1.083, (1.637, 20.4)),  # 10
    (1.939, 1.0, None),
    (INF, 0.3, (1.51, 64.2)),
    (INF, 0.103, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.1072, 5.2168e-02, -2.7958e-02, -1.0335e-02, 1.6346e-02, -8.3555e-03, 0.0, 0.0),
    3: (-90.0, -1.9776e-02, -5.6625e-02, 2.5371e-02, -8.0317e-03, 7.0525e-04, 0.0, 0.0),
    5: (6.0, 6.5309e-02, -3.2469e-01, 3.529e-01, -2.965e-01, 1.3723e-01, -2.2849e-02, 0.0),
    6: (0.0, 1.1035e-01, -2.1014e-01, 9.4168e-02, 5.5595e-02, -1.0989e-01, 5.6059e-02, -9.2753e-03),
    7: (-0.98313, 5.1474e-01, -7.2332e-01, 6.4631e-01, -3.1418e-01, 8.5709e-02, -1.08e-02, 1.6441e-04),
    8: (-0.62786, 1.8858e-01, -3.4399e-01, 5.5306e-01, -5.5708e-01, 3.3611e-01, -1.0081e-01, 1.1588e-02),
    10: (-1.5117, -1.5041e-01, 8.4983e-02, -3.1988e-02, 6.0965e-03, -1.7241e-05, -2.0378e-04, 2.4137e-05),
    11: (-1.7857, -1.1613e-01, 6.2274e-02, -2.6136e-02, 6.8299e-03, -9.9558e-04, 5.9324e-05, 1.6104e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302916B2/embodiment-8")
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
