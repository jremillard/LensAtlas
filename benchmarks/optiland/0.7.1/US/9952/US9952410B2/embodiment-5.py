"""US9952410B2/embodiment-5: wide-angle lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.413, 0.49, (1.535, 55.8)),  # 1
    (1.864, 2.604, None),
    (-1.74, 1.042, (1.583, 30.2)),
    (-1.642, 0.858, None),
    (INF, 0.05, None),  # 5: stop
    (-35.714, 0.481, (1.535, 55.8)),
    (-1.748, 0.273, None),
    (3.811, 0.947, (1.535, 55.8)),
    (-0.782, 0.112, None),
    (-0.596, 0.3, (1.639, 23.5)),  # 10
    (16.99, 0.092, None),
    (-5.835, 0.785, (1.544, 56)),
    (-0.885, 0.193, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.565, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (6.226, -8.3511e-05, 1.0643e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-0.57715, -5.9453e-03, 3.6327e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-0.59869, 3.5021e-02, 1.6574e-03, -8.8199e-04, -1.063e-04, 0.0, 0.0),
    4: (-1.4318, 8.2056e-02, -3.7714e-02, 2.4386e-02, -7.802e-03, 0.0, 0.0),
    6: (-90.0, 1.7484e-01, -7.1407e-01, 1.9098e+00, -4.6321e+00, 3.1105e+00, -1.5688e-17),
    7: (-5.9625, 5.6856e-02, -8.3596e-01, 1.4529e+00, -2.5139e+00, 1.7176e+00, -1.582e-17),
    8: (-2.9203, 1.2843e-01, -6.3376e-01, 4.7883e-01, -5.3467e-01, -2.2077e-16, 0.0),
    9: (-2.5072, 3.2226e-01, -8.1088e-01, -8.3244e-02, 8.6554e-01, -4.9276e-01, -1.6207e-17),
    10: (-1.5352, 4.2821e-01, -6.2892e-01, 2.7348e-01, 4.737e-03, 0.0, 0.0),
    11: (-90.0, -2.0255e-01, 6.0369e-01, -5.2127e-01, 1.7622e-01, -1.9459e-02, 0.0),
    12: (20.0, 1.5808e-01, 8.1276e-02, -1.0155e-01, 4.0548e-02, -5.3096e-03, -1.1216e-04),
    13: (-1.0103, 3.8677e-01, 9.0747e-02, -2.5841e-01, 1.7929e-01, -5.6933e-02, 6.1534e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-5")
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
