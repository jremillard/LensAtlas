"""US9019631B2/embodiment-9: miniature camera lens, 2 elements, 3.47 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.47 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.052, 0.57, (1.632, 63.8)),  # 1
    (2.924, 0.136, None),
    (INF, 0.486, None),  # 3: stop
    (-2.544, 1.625, (1.65, 21.4)),
    (19.508, 0.3, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.56305, 3.9604e-02, 4.1865e-02, -3.1393e-02, -2.2265e-01, 2.0295e-01, 0.0),
    2: (-1.0, -4.7115e-02, 1.0792e-01, -1.5735e+00, 2.7079e+00, 1.3493e+00, 0.0),
    4: (9.6443, -3.2623e-01, 1.0185e-01, -3.951e+00, 1.32e+01, -3.4344e+01, 0.0),
    5: (-68.031, -6.2307e-02, 4.198e-02, -5.2385e-02, 2.8303e-02, -8.9038e-03, 1.2188e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019631B2/embodiment-9")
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
