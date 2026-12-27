"""US8878975B2/embodiment-9: miniature camera lens, 4 elements, 1.85 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.85 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.085, None),  # 1: stop
    (0.74571, 0.367, (1.544, 55.9)),
    (2.0974, 0.102, None),
    (28.5714, 0.23, (1.64, 23.3)),
    (2.76459, 0.105, None),  # 5
    (-3.0821, 0.391, (1.544, 55.9)),
    (-0.43266, 0.03, None),
    (14.8148, 0.241, (1.544, 55.9)),
    (0.45674, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),  # 10
    (INF, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.462928, 6.96321e-02, -3.66977e-01, 4.90285e+00, -3.30507e+01, 0.0, 0.0, 0.0),
    3: (-1.50562, -1.10927e+00, -2.97696e+00, -1.32052e+01, 4.13444e+01, 0.0, 0.0, 0.0),
    4: (-1.0, -2.09065e+00, -4.03232e+00, -2.70633e+01, 4.03291e+02, -8.82246e+02, 0.0, 0.0),
    5: (-8.45028, -4.80904e-01, -3.23076e+00, 7.94006e+00, 4.6777e+01, 0.0, 0.0, 0.0),
    6: (-4.07248, 1.33094e+00, -5.52155e+00, 3.67291e+01, -3.39866e+02, 1.60354e+03, -3.80036e+03, 3.50937e+03),
    7: (-4.35399, -4.5476e-02, 1.84934e+00, 1.0739e+01, -4.61926e+01, -1.17408e+01, 2.09763e+02, -2.10895e+02),
    8: (-1.0, -1.05472e+00, 2.34431e+00, -3.91115e+00, 6.69501e+00, -6.97987e+00, 4.18551e+00, -1.68989e+00),
    9: (-7.08107, -1.02207e+00, 2.87904e+00, -6.60847e+00, 1.01685e+01, -9.97783e+00, 5.65782e+00, -1.37835e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-9")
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
