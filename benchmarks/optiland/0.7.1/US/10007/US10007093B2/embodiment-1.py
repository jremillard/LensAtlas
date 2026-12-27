"""US10007093B2/embodiment-1: miniature camera lens, 6 elements, 9.44 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.44 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.683, 1.171, (1.544, 55.9)),  # 1
    (76.158, 1.218, None),
    (INF, 0.046, None),  # 3: stop
    (9.578, 0.5, (1.66, 20.4)),
    (4.746, 0.132, None),  # 5
    (7.526, 1.86, (1.544, 55.9)),
    (-7.094, 0.742, None),
    (-10.801, 0.784, (1.544, 55.9)),
    (-5.265, 0.1, None),
    (13.959, 0.885, (1.544, 55.9)),  # 10
    (10.916, 3.187, None),
    (-3.274, 1.0, (1.544, 55.9)),
    (-47.649, 1.269, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.1183, 2.8409e-04, 1.0221e-04, 2.1709e-06, -6.5548e-08),
    2: (1.0, 1.3347e-03, 1.6206e-04, 4.6949e-06, -1.0569e-06),
    4: (11.342, -1.4997e-02, 1.3769e-03, -4.3312e-04, 2.7077e-05),
    5: (-10.601, -5.0031e-03, 9.2176e-04, -2.1303e-04, 1.6952e-05),
    6: (-28.114, 1.537e-03, -2.3067e-04, 1.0385e-05, -4.0049e-06),
    7: (-5.5762, -1.1534e-02, -2.7081e-04, 3.9516e-05, -1.6379e-06),
    8: (10.565, -3.8076e-03, -1.2601e-03, 2.7059e-05, 1.0089e-05),
    9: (-0.5032, -1.049e-03, -5.0131e-04, -6.483e-05, 5.0832e-06),
    10: (-50.0, -9.086e-03, 5.6779e-04, -8.0804e-05, 6.104e-07),
    11: (-1.0, -9.6714e-03, 6.0596e-04, -5.1502e-05, 1.3937e-06),
    12: (-0.2033, -2.6125e-03, -1.501e-04, 1.0041e-05, -4.8221e-07),
    13: (-1.0, -2.4677e-03, 1.7995e-05, 2.8982e-07, -1.6015e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007093B2/embodiment-1")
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
