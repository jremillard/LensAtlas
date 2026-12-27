"""US8922914B2/embodiment-4: miniature camera lens, 4 elements, 1.62 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.62 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.074, None),  # 1: stop
    (0.87, 0.336, (1.544, 55.9)),
    (6.337, 0.144, None),
    (-7.468, 0.2, (1.64, 23.3)),
    (2.832, 0.12, None),  # 5
    (-2.722, 0.39, (1.544, 55.9)),
    (-0.356, 0.03, None),
    (1.867, 0.2, (1.544, 55.9)),
    (0.327, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.171, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1743, 9.9589e-02, -1.3397e+00, 9.3531e+00, -5.74e+01, 0.0, 0.0, 0.0),
    3: (-90.0, -8.786e-01, -2.7559e+00, 9.1415e-01, -5.3813e+00, 0.0, 0.0, 0.0),
    4: (-37.453, -2.0774e+00, -3.7878e+00, -4.1628e+00, 2.2081e+02, -4.327e+02, 0.0, 0.0),
    5: (23.076, -8.0543e-01, -3.6426e+00, 1.0666e+01, 0.0, 0.0, 0.0, 0.0),
    6: (21.861, 1.4367e+00, -7.6289e+00, 7.0876e+01, -4.3304e+02, 1.3536e+03, -1.9152e+03, 6.4819e+02),
    7: (-4.2371, -1.0932e+00, 3.4222e+00, 1.6547e+01, -4.9139e+01, -2.9061e+01, 1.8355e+02, -1.4039e+02),
    8: (-10.968, -2.131e+00, 7.8637e+00, -1.797e+01, 2.7942e+01, -2.7634e+01, 1.5451e+01, -3.6964e+00),
    9: (-5.4808, -1.2323e+00, 3.74e+00, -8.4664e+00, 1.2799e+01, -1.2172e+01, 6.4477e+00, -1.4219e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922914B2/embodiment-4")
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
