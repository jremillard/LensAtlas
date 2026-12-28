"""US11579410B2/table-3: miniature camera lens, 3 elements, 3.988 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 3
EPD = 3.988 / 2.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0496, 0.6767, (1.511, 64.17)),  # 1
    (2.0244, 0.2902, None),
    (INF, 0.03, None),  # 3: stop
    (1.8485, 0.2495, (1.528, 55.78)),
    (1.7923, 1.3024, None),  # 5
    (-1.6298, 0.25, (1.528, 55.78)),
    (-7.1273, 0.1802, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2415, -1.4997e-02, -1.94e-02, 1.4354e-01, -5.9301e-01, 1.2546e+00, -1.3337e+00, 5.5769e-01),
    2: (7.3756, 1.408e-01, -1.2529e-01, 2.1054e+00, -9.4535e+00, 2.3099e+01, -2.6522e+01, 1.0825e+01),
    4: (6.0584, 3.6686e-01, 1.0451e-01, 4.4684e-01, -3.1561e+00, 1.2979e+01, -2.0675e+01, 1.0034e+01),
    5: (7.9141, 3.5986e-01, 7.8044e-01, -5.3606e+00, 2.7148e+01, -5.5201e+01, 4.6383e+01, -1.3849e+01),
    6: (-8.232, -9.9174e-01, 2.8964e+00, -1.1036e+01, 2.9201e+01, -4.7668e+01, 4.3402e+01, -1.6145e+01),
    7: (-96.7887, -7.4645e-01, 1.9085e+00, -4.8299e+00, 8.0632e+00, -8.089e+00, 4.3698e+00, -9.3204e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11579410B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
