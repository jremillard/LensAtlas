"""US8724239B2/embodiment-2: miniature camera lens, 3 elements, 1.41 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.41 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.9013, 0.24, (1.64, 23.3)),  # 1
    (18.8253, 0.132, None),
    (INF, 0.05, None),  # 3: stop
    (50.0, 0.767, (1.544, 55.9)),
    (-0.49659, 0.05, None),  # 5
    (1.18135, 0.24, (1.634, 23.8)),
    (0.53711, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.424, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.25306e+00, -1.21239e+00, 2.25266e+00, -1.10175e+01, -2.61077e+01, 8.66176e+01, 0.0),
    2: (0.0, 3.25457e+00, -5.08862e+00, 1.03263e+02, -4.29061e+02, -2.0871e+00, 0.0, 0.0),
    4: (-1.0, 1.24472e+00, 1.39356e-01, -5.10381e+01, 1.36217e+02, -2.03115e+00, 0.0, 0.0),
    5: (-0.853862, 1.55132e-01, -2.36185e-01, -7.15161e+00, 1.44659e+01, -1.66525e+01, -1.62052e+01, 0.0),
    6: (-17.1915, -1.02866e+00, -6.20494e-01, -4.58334e-01, 4.37274e+00, -7.18595e+01, -1.0268e+01, 1.62863e+02),
    7: (-1.08846, -3.31979e+00, 1.07762e+01, -3.16773e+01, 5.69854e+01, -5.18324e+01, 1.12257e+01, 9.15757e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724239B2/embodiment-2")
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
