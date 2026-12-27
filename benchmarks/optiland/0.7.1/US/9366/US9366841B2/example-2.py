"""US9366841B2/example-2: miniature camera lens, 6 elements, 4.13 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.13 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.442, 0.565, (1.535, 56.1)),  # 1
    (-5.109, -0.025, None),
    (INF, 0.063, None),  # 3: stop
    (2.787, 0.339, (1.6355, 24)),
    (1.205, 0.221, None),  # 5
    (4.063, 0.606, (1.535, 56.1)),
    (-4.223, 0.493, None),
    (-1.252, 0.347, (1.6142, 26)),
    (-1.864, 0.025, None),
    (4.269, 0.514, (1.535, 56.1)),  # 10
    (-1.899, 0.124, None),
    (-3.182, 0.415, (1.535, 56.1)),
    (1.945, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.815, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.5302, -8.012e-03, 1.071e-02, -3e-02, 2.012e-02, 2.364e-03, -6.57e-03, 0.0),
    2: (-172.1, 1.874e-02, -7.611e-03, 3.263e-02, -4.966e-02, 1.001e-02, 2.58e-03, 0.0),
    4: (-11.94, 9.143e-03, -2.174e-02, 5.124e-02, -6.783e-02, 7.778e-03, 4.338e-03, -8.002e-03),
    5: (-5.216, 4.034e-02, -1.31e-02, -1.655e-02, -3.91e-03, 2.559e-03, -5.434e-04, -7.361e-03),
    6: (-12.95, 1.18e-02, 1.303e-02, -6.147e-03, 3.48e-02, -1.493e-02, 9.846e-04, 6.733e-04),
    7: (-3.238, -2.248e-02, 1.301e-02, -7.431e-02, 5.05e-02, -6.288e-03, -1.521e-03, -1.611e-04),
    8: (0.3974, 2.419e-01, -1.564e-01, 1.215e-01, -3.064e-02, -7.119e-04, 4.073e-03, 0.0),
    9: (-0.4369, -4.915e-02, 4.233e-02, 2.514e-03, -3.558e-03, -5.412e-03, 0.0, 0.0),
    10: (-17.42, -1.407e-01, 3.999e-02, -1.075e-02, -1.509e-03, -1.967e-03, 0.0, 0.0),
    11: (-20.47, 3.303e-02, -1.626e-02, -2.318e-03, 4.436e-04, 1.642e-04, 0.0, 0.0),
    12: (-3.169, 1.486e-03, 3.863e-03, 9.2e-05, -4.057e-05, -3.995e-05, 1.148e-06, 1.324e-06),
    13: (-20.44, -4.467e-02, 5.836e-03, -6.978e-04, 8.093e-06, 8.086e-06, 8.094e-07, -2.979e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366841B2/example-2")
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
