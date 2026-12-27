"""US8736986B2/embodiment-5: miniature camera lens, 2 elements, 3.11 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.11 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.178, 0.57, (1.592, 68.4)),  # 1
    (-13.147, 0.1, None),
    (INF, 0.772, None),  # 3: stop
    (5.613, 1.258, (1.634, 23.8)),
    (3.431, 0.45, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.456, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.4638, -3.8849e-02, -1.3785e-01, -3.1973e-01, 7.0074e-01, -9.3034e-01, 4.0173e-01, 0.0),
    2: (-82.608, -2.229e-01, -9.2221e-02, -6.4812e-01, 3.2215e+00, -4.0775e+00, -2.6564e-06, 0.0),
    4: (47.616, -2.3509e-01, 4.4553e-02, -1.0146e+00, 2.6667e+00, -4.1085e+00, 1.6653e+00, 1.4621e-04),
    5: (-2.3639, -3.5376e-02, -7.7705e-02, 7.2255e-02, -5.0322e-02, 1.8638e-02, -3.2791e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736986B2/embodiment-5")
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
