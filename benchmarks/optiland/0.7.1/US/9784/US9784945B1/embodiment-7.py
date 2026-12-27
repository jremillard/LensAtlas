"""US9784945B1/embodiment-7: wide-angle lens, 4 elements, 1.58 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.58 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.511, 0.55, (1.537, 55.9)),  # 1
    (5.506, 0.948, None),
    (INF, 0.103, None),  # 3: stop
    (2.352, 0.796, (1.537, 55.9)),
    (-1.052, 0.1, None),  # 5
    (-1.411, 0.25, (1.619, 23.3)),
    (-3.393, 0.1, None),
    (0.876, 0.306, (1.537, 55.9)),
    (1.129, 0.3, None),
    (INF, 0.7, (1.51, 64.2)),  # 10
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, 1.9632e-01, -9.4357e-02, 6.5137e-02, -4.3074e-02, 2.8272e-02, -9.2573e-03),
    2: (-19.992, 2.7969e-01, 5.4624e-01, -2.6041e+00, 5.5304e+00, -5.3632e+00, 1.8413e+00),
    4: (-74.928, 4.5468e-01, -4.1859e+00, 2.5038e+01, -1.239e+02, 3.0586e+02, -2.7197e+02),
    5: (0.24317, 1.0791e+00, -6.6209e+00, 1.1171e+01, 2.6644e+00, -3.0023e+01, 2.5053e+01),
    6: (0.099652, 2.645e+00, -1.2062e+01, 2.6499e+01, -3.5783e+01, 3.0144e+01, -1.1454e+01),
    7: (10.411, 1.1907e+00, -4.1044e+00, 6.9366e+00, -6.5758e+00, 3.6651e+00, -8.7593e-01),
    8: (-3.0275, -1.354e-01, -7.2669e-01, 1.4313e+00, -1.9692e+00, 1.556e+00, -5.1143e-01),
    9: (-0.43559, -9.5302e-02, -6.3134e-01, 9.1597e-01, -7.0986e-01, 2.8841e-01, -5.1069e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9784945B1/embodiment-7")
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
