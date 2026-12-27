"""US9952410B2/embodiment-2: miniature camera lens, 6 elements, 1.3 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.3 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.616, 0.619, (1.535, 55.8)),  # 1
    (2.456, 2.125, None),
    (-1.596, 1.069, (1.544, 56)),
    (-2.173, 0.655, None),
    (INF, 0.054, None),  # 5: stop
    (2.35, 0.639, (1.535, 55.8)),
    (-1.432, 0.218, None),
    (-2.05, 0.967, (1.535, 55.8)),
    (-0.68, 0.156, None),
    (-0.528, 0.3, (1.639, 23.5)),  # 10
    (-4.884, 0.05, None),
    (-5.85, 1.139, (1.544, 56)),
    (-0.803, 0.052, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.656, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.48872, 1.2584e-03, -9.1576e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.41572, -5.8749e-03, 2.7724e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-0.86027, 4.4495e-02, 4.6145e-03, -2.4046e-03, -1.1564e-04, 0.0, 0.0),
    4: (-1.5523, 8.3941e-02, -2.5457e-02, 4.0628e-02, -2.0448e-02, 0.0, 0.0),
    6: (-19.96, 2.5185e-01, -5.4369e-01, 1.5069e+00, -4.0096e+00, 3.1105e+00, 0.0),
    7: (-4.4924, 6.6536e-02, -6.8321e-01, 1.4822e+00, -2.9408e+00, 1.7176e+00, 0.0),
    8: (-5.7045, 1.7037e-01, -5.9222e-01, -3.9692e-02, 1.7446e-03, 0.0, 0.0),
    9: (-1.6796, 4.3304e-01, -5.6695e-01, -3.1208e-01, 9.6137e-01, -4.9276e-01, 0.0),
    10: (-1.1768, 4.8987e-01, -4.5409e-01, 3.3865e-01, -1.4937e-01, 0.0, 0.0),
    11: (4.334, -2.2273e-01, 6.746e-01, -5.4249e-01, 1.7902e-01, -1.9459e-02, 0.0),
    12: (6.0663, 1.4113e-01, 6.3765e-02, -8.9602e-02, 3.7543e-02, -5.3096e-03, -1.1216e-04),
    13: (-1.8537, 1.5232e-01, 8.3775e-02, -2.2716e-01, 1.7964e-01, -5.6933e-02, 6.1534e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-2")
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
