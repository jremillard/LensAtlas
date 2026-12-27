"""US9488807B2/embodiment-9: miniature camera lens, 5 elements, 5.09 mm, f/1.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.09 / 1.34

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.8, None),  # 1: stop
    (2.524, 1.515, (1.537, 55.9)),
    (4.73, 0.098, None),
    (2.125, 0.391, (1.62, 23.5)),
    (2.213, 0.787, None),  # 5
    (-51.694, 1.08, (1.527, 55.7)),
    (-64.437, 0.093, None),
    (14.678, 0.988, (1.527, 55.7)),
    (-1.78, 0.265, None),
    (-3.789, 0.761, (1.527, 55.7)),  # 10
    (2.178, 0.5, None),
    (INF, 0.21, (1.51, 64.2)),
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.5248, 2.0864e-02, -4.6964e-03, 5.4524e-03, -2.9531e-03, 7.9809e-04, -9.3135e-05, 2.6713e-06),
    3: (4.6255, -7.2859e-02, 4.2474e-02, -2.0222e-02, 5.7903e-03, -9.645e-04, 6.3257e-05, -1.6303e-06),
    4: (-3.9322, -3.7434e-02, 2.7607e-03, 1.6733e-02, -2.076e-02, 1.119e-02, -2.8952e-03, 2.8747e-04),
    5: (-10.954, 9.3992e-02, -1.033e-01, 7.6195e-02, -3.9783e-02, 1.4617e-02, -3.2325e-03, 3.3052e-04),
    6: (20.0, -4.7087e-02, 4.3505e-02, -7.1116e-02, 6.2992e-02, -3.1851e-02, 8.7172e-03, -9.8108e-04),
    7: (90.0, 1.1566e-01, -1.7255e-01, 8.5062e-02, -2.3767e-02, 4.2325e-03, -4.4326e-04, 2.0452e-05),
    8: (-52.218, 1.6423e-01, -1.3734e-01, 6.548e-02, -2.4799e-02, 6.7083e-03, -1.0278e-03, 6.3692e-05),
    9: (-16.068, -6.9133e-02, 1.5409e-01, -1.0109e-01, 3.1564e-02, -5.1816e-03, 4.2672e-04, -1.3768e-05),
    10: (-90.0, -5.4566e-02, 2.9719e-02, -1.9377e-02, 6.7369e-03, -1.1439e-03, 9.4003e-05, -3.0202e-06),
    11: (-0.51117, -1.0946e-01, 4.218e-02, -1.5686e-02, 3.7821e-03, -5.3369e-04, 3.9926e-05, -1.2268e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488807B2/embodiment-9")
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
