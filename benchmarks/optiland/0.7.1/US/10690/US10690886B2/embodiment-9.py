"""US10690886B2/embodiment-9: miniature camera lens, 7 elements, 3.76 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 3.76 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.998, 0.327, (1.545, 56)),  # 1
    (4.523, 0.045, None),  # 2: stop
    (3.398, 0.25, (1.544, 55.9)),
    (5.472, 0.308, None),
    (-5.432, 0.251, (1.671, 19.3)),  # 5
    (30.085, 0.035, None),
    (4.186, 0.589, (1.544, 55.9)),
    (INF, 0.304, None),
    (3.516, 0.315, (1.671, 19.3)),
    (2.445, 0.144, None),  # 10
    (4.308, 0.518, (1.584, 28.2)),
    (-2.073, 0.487, None),
    (-6.443, 0.311, (1.584, 28.2)),
    (1.521, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.039672, 7.7401e-03, 3.0804e-02, -3.037e-01, 1.4679e+00, -4.0003e+00, 6.6831e+00, -6.7217e+00, 3.7358e+00, -8.8727e-01),
    2: (14.446, 1.7672e-02, -6.4501e-01, 2.2098e+00, -3.8926e+00, 1.5929e+00, 7.9012e+00, -1.6718e+01, 1.361e+01, -4.1239e+00),
    3: (-2.731, -1.8162e-03, -5.984e-01, 1.337e+00, -1.4049e-01, -6.8742e+00, 1.9414e+01, -2.6125e+01, 1.7889e+01, -4.9336e+00),
    4: (-30.733, 1.0668e-02, -5.2944e-01, 2.1221e+00, -6.9966e+00, 1.6662e+01, -2.5987e+01, 2.5154e+01, -1.374e+01, 3.2905e+00),
    5: (9.6593, 5.3791e-02, -4.2111e-01, 5.4365e-01, 4.773e-01, -3.6072e+00, 7.5603e+00, -8.5351e+00, 5.179e+00, -1.3157e+00),
    6: (-90.0, 2.1519e-01, -1.3982e+00, 4.0526e+00, -8.3118e+00, 1.2229e+01, -1.2367e+01, 7.9708e+00, -2.8796e+00, 4.3498e-01),
    7: (-18.02, 1.6876e-01, -1.2097e+00, 3.734e+00, -8.1507e+00, 1.236e+01, -1.2554e+01, 7.9994e+00, -2.8428e+00, 4.2559e-01),
    8: (0.0, -1.3495e-01, 6.8617e-02, -4.2533e-02, -2.6374e-01, 6.0786e-01, -6.4038e-01, 3.8051e-01, -1.2405e-01, 1.7558e-02),
    9: (-17.874, -2.4936e-01, 3.5163e-01, -8.4699e-01, 1.7223e+00, -2.5677e+00, 2.4181e+00, -1.3624e+00, 4.2754e-01, -5.8473e-02),
    10: (-41.394, 1.5251e-02, -5.9718e-01, 1.2067e+00, -1.4605e+00, 1.1196e+00, -5.6323e-01, 1.8612e-01, -3.6876e-02, 3.3047e-03),
    11: (-41.393, 8.54e-02, -2.9201e-01, 3.2632e-02, 5.1046e-01, -8.0466e-01, 6.1278e-01, -2.6184e-01, 5.9643e-02, -5.5773e-03),
    12: (-11.936, 5.2106e-02, -7.8041e-02, -7.6582e-02, 2.0714e-01, -1.808e-01, 8.5092e-02, -2.2837e-02, 3.2789e-03, -1.9549e-04),
    13: (4.7041, -2.2569e-01, -1.0191e-01, 3.2903e-01, -3.1515e-01, 1.7202e-01, -5.5769e-02, 1.0525e-02, -1.0655e-03, 4.4637e-05),
    14: (-4.2107, -2.8072e-01, 2.1935e-01, -1.1999e-01, 4.5902e-02, -1.2192e-02, 2.194e-03, -2.5504e-04, 1.7242e-05, -5.1239e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690886B2/embodiment-9")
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
