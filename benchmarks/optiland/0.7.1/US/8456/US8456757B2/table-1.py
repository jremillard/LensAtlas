"""US8456757B2/table-1: miniature camera lens, 5 elements, 4.4 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.4 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.51904, 0.669, (1.544, 55.9)),  # 1
    (118.96, 0.047, None),
    (INF, 0.063, None),  # 3: stop
    (-3.2907, 0.28, (1.634, 23.8)),
    (3.3459, 0.073, None),  # 5
    (1.31585, 0.327, (1.634, 23.8)),
    (1.93701, 0.827, None),
    (-5.4928, 0.725, (1.544, 55.9)),
    (-1.07781, 0.345, None),
    (-1.11594, 0.35, (1.535, 56.3)),  # 10
    (-24.2542, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.692979, 1.63664e-02, 9.69131e-03, -3.27472e-02, 3.55548e-02, -2.56738e-02, 0.0),
    2: (-1.0, 3.91764e-02, -1.08401e-01, 9.52113e-02, -6.3605e-02, 1.58312e-02, 0.0),
    4: (-51.2353, 1.61879e-01, -1.79929e-01, 1.7139e-01, -7.0995e-02, 1.15627e-02, 0.0),
    5: (-90.0, 2.29029e-01, -1.09121e-01, 5.53679e-02, 1.14105e-01, -6.75654e-02, 0.0),
    6: (-10.3531, 7.26139e-02, -1.67768e-01, 8.251e-02, -5.76498e-04, 0.0, 0.0),
    7: (-6.13281, 2.87972e-03, -3.55527e-02, -2.84764e-02, 2.79156e-02, 1.23882e-02, -1.12346e-02),
    8: (-2.86502, -9.4912e-02, 1.70602e-02, 1.83698e-02, -1.19666e-02, -7.8123e-04, 5.1232e-04),
    9: (-0.827678, 8.02609e-02, -4.16551e-02, 3.83033e-02, -8.60525e-03, -2.83084e-04, 5.79988e-05),
    10: (-2.22242, 9.45058e-02, -3.37171e-02, 6.94329e-03, -7.22666e-04, 2.24934e-05, -8.50653e-08),
    11: (-1.0, 1.02039e-02, -1.46765e-02, 3.03132e-03, -2.76994e-04, -1.9289e-05, 4.01424e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456757B2/table-1")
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
