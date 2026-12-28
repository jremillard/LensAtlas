"""US8649115B2/embodiment-9: miniature camera lens, 5 elements, 3.03 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.03 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.991, 0.337, (1.544, 55.9)),  # 1
    (-3.628, -0.053, None),
    (INF, 0.283, None),  # 3: stop
    (-75.614, 0.298, (1.65, 21.4)),
    (-44.697, 0.235, None),  # 5
    (-2.534, 0.24, (1.65, 21.4)),
    (75.075, 0.05, None),
    (17.211, 1.188, (1.53, 55.8)),
    (-0.689, 0.119, None),
    (2.988, 0.35, (1.544, 55.9)),  # 10
    (0.586, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.476, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -9.4309e-02, -1.537e-01, 3.9108e-02, -3.8976e-01, 3.5257e-02, -7.8809e-02),
    2: (-50.0, -2.1428e-01, -2.4932e-02, -2.3695e-01, 2.4173e-01, -2.9449e-01, 1.4813e-01),
    4: (-50.0, 6.8379e-03, -3.3997e-01, 3.982e-01, -9.8008e-01, 1.2848e+00, -3.2624e-01),
    5: (-1.0, -6.6708e-03, -3.8811e-01, 3.2437e-01, -3.7977e-01, 2.1951e-01, 1.7411e-01),
    6: (-16.622, -1.429e-01, -8.2356e-02, 2.2952e-02, 3.7445e-01, -2.5229e-01, 0.0),
    7: (-1.0, 1.458e-02, -7.6401e-02, 1.4279e-01, -4.7091e-02, -1.1638e-02, 0.0),
    8: (-50.0, 2.2047e-03, 1.1943e-01, -2.4212e-01, 2.6432e-01, -1.381e-01, 2.7635e-02),
    9: (-4.0898, -2.0482e-01, 2.2931e-01, -1.5957e-01, 6.3304e-02, 1.5251e-03, -3.9101e-03),
    10: (-35.511, -1.0091e-01, 7.4443e-03, -1.1009e-04, 7.2005e-04, 1.2472e-04, -8.0904e-05),
    11: (-4.2681, -9.1866e-02, 3.1013e-02, -9.6271e-03, 1.7555e-03, -1.8274e-04, 8.0828e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649115B2/embodiment-9")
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
