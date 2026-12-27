"""US9244254B2/example-1: miniature camera lens, 3 elements, 2.44 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.44 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.04, 0.396, (1.5346, 56.1)),  # 1: stop
    (2.201, 0.278, None),
    (125.618, 0.259, (1.5346, 56.1)),
    (-14.232, 0.378, None),
    (1.914, 0.913, (1.5346, 56.1)),  # 5
    (1.737, 0.12, None),
    (INF, 0.15, (1.5168, 64.2)),
    (INF, 0.528, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.639e-03, 1.07e+00, -3.922e+00, -2.016e+01, 7.498e+01, 3.081e+02, -1.097e+03),
    2: (0.0, -2.81e-03, -1.371e-01, 3.37e+00, -9.748e+00, -2.277e+01, 1.283e+02, -1.747e+02),
    3: (0.0, -9.117e-01, 4.168e+00, -1.704e+01, 3.536e+01, -2.068e+01, 8.649e+00, -7.136e+01),
    4: (0.0, -1.058e+00, 3.044e+00, -7.3e+00, 1.019e+01, -2.307e+00, 1.513e+00, -4.87e+00),
    5: (0.0, -6.571e-01, 3.139e-01, -1.594e-01, -2.094e-01, 3.162e-01, 2.091e-02, -7.241e-02),
    6: (0.0, -2.403e-01, 1.316e-02, 3.097e-02, -1.16e-02, -7.624e-03, 5.286e-03, -9.037e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244254B2/example-1")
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
