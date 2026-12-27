"""US8804253B2/embodiment-7: miniature camera lens, 5 elements, 4.25 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.25 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.185, None),  # 1: stop
    (1.57649, 0.51, (1.569, 71.3)),
    (5.9298, 0.094, None),
    (29.4118, 0.275, (1.634, 23.8)),
    (4.7138, 0.141, None),  # 5
    (1.97146, 0.275, (1.544, 55.9)),
    (1.96438, 0.711, None),
    (18.5156, 0.535, (1.544, 55.9)),
    (-3.4784, 0.395, None),
    (-30.9182, 0.678, (1.535, 56.3)),  # 10
    (2.28011, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.421, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.588792, -8.7687e-03, -1.81272e-02, -4.06312e-02, 2.52073e-02, -3.45227e-02, 0.0),
    3: (-1.0, -3.09057e-02, -1.02633e-01, -2.85102e-02, 1.25571e-01, -8.29946e-02, 0.0),
    4: (-15.0, 1.78065e-01, -1.911e-01, 1.91969e-01, -5.68565e-02, -3.89833e-03, 0.0),
    5: (-1.0, 1.29906e-01, 4.34846e-02, 2.37611e-02, 2.50184e-02, -1.46225e-02, 0.0),
    6: (-1.5022, -2.55361e-01, 1.93404e-01, -1.71055e-01, 1.92814e-01, -3.90348e-02, 0.0),
    7: (-4.9295, -1.2911e-01, 3.32451e-02, 3.93013e-02, -3.00141e-02, 3.66262e-02, 1.37904e-04),
    8: (-1.0, 3.82694e-03, 2.12856e-02, -1.01102e-01, 1.10067e-01, -5.83205e-02, 1.15645e-02),
    9: (-4.4184, 6.14128e-03, -1.07511e-02, 4.54042e-03, 6.27125e-03, -3.35996e-03, 3.13978e-04),
    10: (-1.0, -1.69575e-01, 1.18945e-02, 1.99962e-02, -3.68653e-03, 6.33162e-04, -2.47705e-04),
    11: (-0.960473, -1.62918e-01, 6.09555e-02, -2.11131e-02, 4.96811e-03, -6.84575e-04, 4.00487e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8804253B2/embodiment-7")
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
