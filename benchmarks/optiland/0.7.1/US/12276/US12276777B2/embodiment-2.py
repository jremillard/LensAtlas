"""US12276777B2/embodiment-2: miniature camera lens, 7 elements, 1.99 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.99 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.369, 0.521, (1.804, 46.5)),  # 1
    (2.396, 1.594, None),
    (3.344, 0.52, (1.544, 56)),
    (1.297, 0.849, None),
    (4.886, 1.311, (1.904, 31.3)),  # 5
    (-9.199, 0.568, None),
    (INF, 0.137, None),  # 7: stop
    (5.789, 1.106, (1.544, 56)),
    (-2.731, 0.218, None),
    (-13.754, 0.466, (1.671, 19.2)),  # 10
    (2.183, 0.174, None),
    (3.586, 1.436, (1.544, 56)),
    (-9.328, 1.096, None),
    (2.051, 1.108, (1.544, 56)),
    (3.873, 0.6, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.671, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-11.699, -3.1466e-02, 5.7005e-03, 1.7139e-04, -2.962e-04, 3.7515e-05, 3.1431e-06, -6.4629e-07),
    4: (-1.8487, -1.8878e-02, 1.7675e-02, -5.7612e-03, 2.0257e-03, -3.2734e-04, -5.9497e-05, 3.4124e-05),
    8: (-9.5121, 2.1938e-02, -8.104e-03, 1.4851e-02, -4.4863e-03, -1.5117e-02, 1.478e-02, -4.4367e-03),
    9: (-2.256, -2.8321e-02, -5.5307e-03, 3.4635e-02, -2.989e-02, 4.4789e-03, 2.5187e-03, -8.6364e-04),
    10: (88.179, -1.4719e-01, 4.7406e-02, 1.0986e-02, -2.2098e-02, 9.2066e-03, -5.261e-03, 1.6473e-03),
    11: (-5.1296, -6.8333e-02, 3.2423e-02, -6.2993e-03, -6.1683e-04, 2.821e-04, 2.764e-05, -1.065e-05),
    12: (-2.5599, -7.0005e-03, -1.1421e-02, 6.9282e-03, -1.7145e-03, 5.7727e-05, 4.7319e-05, -6.2306e-06),
    13: (1.8211, -4.9345e-02, 2.0477e-02, -7.0081e-03, 1.25e-03, -2.4459e-05, -2.917e-05, 3.579e-06),
    14: (-3.5454, -2.4399e-03, -5.9364e-04, 1.2636e-04, -3.0634e-05, 9.3894e-07, 4.2834e-07, -3.1561e-08),
    15: (-0.2528, -2.0391e-02, 1.805e-03, -1.5381e-04, -4.5386e-06, 1.4706e-06, -1.4107e-08, -5.0126e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12276777B2/embodiment-2")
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
