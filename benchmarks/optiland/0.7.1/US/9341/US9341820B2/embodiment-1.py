"""US9341820B2/embodiment-1: miniature camera lens, 5 elements, 9.65 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.65 / 1.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.467, 1.746, (1.544, 55.9)),  # 1
    (16.567, 0.051, None),
    (INF, 1.279, None),  # 3: stop
    (-3.648, 0.5, (1.65, 21.5)),
    (-7.21, 0.456, None),  # 5
    (-4.956, 0.737, (1.65, 21.5)),
    (-2.294, 0.125, None),
    (4.82, 1.201, (1.65, 21.5)),
    (1.392, 0.146, None),
    (1.855, 1.86, (1.535, 56.3)),  # 10
    (7.834, 1.0, None),
    (INF, 4.0, (2.003, 28.3)),
    (INF, 1.824, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.8042, 1.5304e-03, -8.9542e-05, -6.7025e-06, -3.0587e-07, -2.7294e-08, 0.0, 0.0),
    2: (-47.069, 8.0598e-04, -1.4511e-04, -2.6261e-05, 1.9556e-07, 6.3086e-08, 0.0, 0.0),
    4: (-2.6572, 9.8554e-03, -2.4941e-03, 3.3016e-04, -3.3256e-05, 2.0053e-06, -4.6175e-08, 0.0),
    5: (0.98435, 3.0832e-03, -1.7015e-03, 1.7285e-04, 1.4625e-06, -1.1317e-06, 5.1055e-08, 0.0),
    6: (-3.5805, -1.9891e-02, 5.088e-03, -7.3257e-04, 8.2342e-05, -5.6132e-06, 1.6014e-07, 0.0),
    7: (-5.3871, -1.2811e-02, 3.1927e-03, -2.889e-04, 7.6028e-06, 1.5699e-06, -1.868e-07, 6.1799e-09),
    8: (-1.0392, 9.3585e-03, -2.0401e-03, 1.4093e-04, -3.1965e-06, 1.934e-07, -3.8218e-08, 0.0),
    9: (-3.375, 1.0305e-02, 4.4585e-03, -2.4466e-03, 4.4169e-04, -2.4383e-05, -1.8018e-06, 1.7674e-07),
    10: (-2.4268, -1.1912e-02, 1.5311e-02, -6.1542e-03, 1.404e-03, -1.8755e-04, 1.4054e-05, -4.692e-07),
    11: (-0.48592, 3.8325e-03, -8.7642e-04, 1.3984e-04, 9.5682e-05, -4.8338e-05, 9.1339e-06, -5.9032e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341820B2/embodiment-1")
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
