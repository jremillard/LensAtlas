"""US8576496B2/embodiment-4: miniature camera lens, 2 elements, 2.73 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.73 / 2.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.046, None),  # 1: stop
    (1.562, 1.072, (1.632, 63.8)),
    (-14.055, 0.522, None),
    (-22.458, 0.938, (1.64, 23.3)),
    (2.931, 0.3, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.275, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.13991, -1.8472e-01, 1.8226e+00, -1.1998e+01, 3.7215e+01, -4.4782e+01, 0.0),
    3: (-10.286, -1.9108e-01, -1.6319e-02, -9.7195e-01, 1.8261e+00, -1.4591e+00, 0.0),
    4: (-1.0, -4.474e-01, -1.698e+00, 1.1432e+01, -4.7935e+01, 9.632e+01, -8.8882e+01),
    5: (-4.4192, -2.2656e-01, 1.7233e-01, -1.8424e-01, 1.2943e-01, -5.7653e-02, 1.1441e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576496B2/embodiment-4")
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
