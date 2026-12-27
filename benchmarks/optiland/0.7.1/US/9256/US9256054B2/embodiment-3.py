"""US9256054B2/embodiment-3: miniature camera lens, 6 elements, 2.78 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.78 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.07, None),  # 1: stop
    (1.715, 0.25, (1.603, 38)),
    (4.215, 0.035, None),
    (3.108, 0.361, (1.544, 55.9)),
    (7.829, 0.05, None),  # 5
    (3.009, 0.24, (1.639, 23.5)),
    (1.685, 0.154, None),
    (5.125, 0.309, (1.53, 55.8)),
    (-7.537, 0.285, None),
    (-2.513, 0.272, (1.65, 21.4)),  # 10
    (-4.431, 0.035, None),
    (1.089, 0.671, (1.535, 55.7)),
    (0.973, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.396, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5098, -1.1391e-01, -5.5349e-02, -3.589e-01, 7.2515e-01, -1.1192e+00, 1.4804e+00, 0.0),
    3: (-1.3461, -1.4239e-01, -4.3596e-01, 8.1379e-01, 2.8553e-01, -1.6346e+00, 1.238e+00, 0.0),
    4: (3.6122, 1.1482e-01, -3.3194e-01, 1.1988e-01, 2.1991e+00, -3.1161e+00, -3.3031e-01, 0.0),
    5: (-90.0, -1.2397e-01, 8.9093e-02, -2.7215e+00, 3.9313e+00, 1.9145e+00, -4.453e+00, 0.0),
    6: (-10.307, -5.0305e-01, 1.6758e-02, -7.7776e-01, -1.5808e+00, 1.0944e+01, -9.1003e+00, 0.0),
    7: (-10.671, -1.2437e-01, 2.4043e-01, -2.8249e+00, 1.0173e+01, -1.6114e+01, 9.5068e+00, 0.0),
    8: (-90.0, 3.5163e-02, -1.9659e-01, 1.2428e+00, -3.0279e+00, 1.0144e-01, 7.968e+00, -8.4328e+00),
    9: (-6.7476, -2.2735e-02, -7.1052e-01, 2.6692e+00, -5.0652e+00, 5.162e+00, -2.0569e+00, 0.0),
    10: (-50.0, 5.1389e-01, -2.5914e+00, 8.464e+00, -2.2645e+01, 3.7847e+01, -3.4585e+01, 1.2846e+01),
    11: (-12.492, -3.4345e-01, 1.8933e+00, -5.6498e+00, 8.9998e+00, -8.0961e+00, 3.782e+00, -6.9747e-01),
    12: (-17.233, -5.0815e-01, 2.8136e-01, -6.4635e-02, 5.0463e-03, 6.4105e-03, 5.6469e-04, -1.3543e-03),
    13: (-5.2669, -2.2421e-01, 1.3904e-01, -5.7943e-02, 9.51e-03, 3.7537e-04, -1.8603e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9256054B2/embodiment-3")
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
