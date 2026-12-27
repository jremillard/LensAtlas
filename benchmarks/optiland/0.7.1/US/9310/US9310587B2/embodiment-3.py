"""US9310587B2/embodiment-3: miniature camera lens, 5 elements, 3.06 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.06 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (-101.951, 0.414, (1.57, 55.5)),  # 1
    (-1.942, -0.056, None),
    (INF, 0.101, None),  # 3: stop
    (2.008, 0.237, (1.639, 23.5)),
    (1.214, 0.223, None),  # 5
    (-74.488, 0.61, (1.57, 55.5)),
    (-1.914, 0.6, None),
    (-0.74, 0.3, (1.639, 23.5)),
    (-1.134, 0.05, None),
    (1.18, 0.821, (1.535, 55.7)),  # 10
    (1.234, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, -4.1541e-02, 3.1672e-02, -3.3042e-01, 9.6643e-01, -1.4583e+00, 1.0069e+00, -2.5893e-01),
    2: (-18.83, -6.0686e-02, -4.1341e-02, 7.086e-02, 1.0801e-01, -9.5896e-01, 1.4624e+00, -6.911e-01),
    4: (-22.228, 1.8677e-01, -7.4076e-01, 1.6938e+00, -3.6955e+00, 4.2859e+00, -1.6215e+00, -9.4251e-01),
    5: (-8.4061, 5.371e-02, -1.2595e-01, -3.5179e-02, -1.4392e-01, 3.5854e-01, -3.8129e-01, 1.1767e-01),
    6: (-1.0, 3.8951e-03, 2.1825e-01, -5.7086e-01, 1.1253e+00, -1.3792e+00, 9.2401e-01, -2.4446e-01),
    7: (-13.884, -1.8118e-01, 2.4388e-01, -3.4589e-01, 2.7141e-01, -1.1446e-01, -1.1124e-02, 5.7307e-02),
    8: (-4.2391, 4.1589e-01, -8.4963e-01, 1.1671e+00, -1.2146e+00, 7.6872e-01, -2.8109e-01, 3.8248e-02),
    9: (-4.4554, 2.7463e-01, -3.5308e-01, 3.1129e-01, -1.96e-01, 6.5842e-02, -8.5005e-03, 2.2716e-04),
    10: (-6.5154, -1.0926e-01, 3.7605e-02, -4.2205e-02, 3.3736e-02, -1.5102e-02, 3.4661e-03, -3.0618e-04),
    11: (-6.1654, -2.4362e-02, -1.7885e-02, 1.2993e-02, -4.6987e-03, 9.2687e-04, -9.5929e-05, 4.011e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9310587B2/embodiment-3")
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
