"""US10908391B2/embodiment-6: miniature camera lens, 4 elements, 1.85 mm, f/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1000.0
STOP = 3
EPD = 1.85 / 1.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.283, 0.388, (1.617, 23.5)),  # 1
    (1.617, 0.116, None),
    (INF, 0.158, None),  # 3: stop
    (1.482, 0.304, (1.617, 23.5)),
    (2.542, 0.213, None),  # 5
    (-2.428, 0.534, (1.617, 23.5)),
    (-1.02, 0.03, None),
    (0.974, 0.28, (1.617, 23.5)),
    (0.753, 0.5, None),
    (INF, 0.21, (1.508, 64.2)),  # 10
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.1584, -2.4317e-02, 3.769e-01, -1.3749e+00, 2.5124e+00, -2.3788e+00, 8.2474e-01, 0.0),
    2: (0.12453, -3.5094e-01, 1.0381e+00, -4.1289e+00, 8.1186e+00, -8.4296e+00, 3.5727e+00, 0.0),
    4: (1.4778, -5.8204e-02, -1.6718e+00, 5.1637e+00, -1.5266e+01, 1.949e+01, -8.721e+00, 0.0),
    5: (-14.548, 5.5701e-01, -1.8841e+00, 3.8611e+00, -7.2325e+00, 6.7692e+00, -2.3319e+00, 0.0),
    6: (-84.543, -1.3733e-02, -2.5444e-02, 2.102e+00, -3.5387e+00, 7.692e-02, 3.4222e+00, -1.9158e+00),
    7: (-1.4861, -2.6832e-01, 1.6194e+00, -4.274e+00, 5.3461e+00, -6.7378e-01, -3.0872e+00, 1.5248e+00),
    8: (-2.1798, -1.0464e+00, 3.1031e+00, -7.6438e+00, 1.1599e+01, -1.0114e+01, 4.5939e+00, -8.3426e-01),
    9: (-2.86, -5.2267e-01, 9.3634e-01, -1.4893e+00, 1.5479e+00, -9.5306e-01, 3.0494e-01, -3.841e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908391B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
