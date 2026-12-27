"""US10627602B2/embodiment-3: miniature camera lens, 6 elements, 3.39 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.39 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.904, 0.48, (1.544, 55.9)),  # 1
    (5.537, 0.038, None),
    (INF, 0.021, None),  # 3: stop
    (2.824, 0.24, (1.66, 20.4)),
    (2.345, 0.35, None),  # 5
    (18.822, 0.616, (1.544, 55.9)),
    (-4.491, 0.281, None),
    (-0.906, 0.318, (1.639, 23.3)),
    (-1.05, 0.05, None),
    (4.586, 0.711, (1.544, 55.9)),  # 10
    (-7.788, 0.187, None),
    (2.51, 0.453, (1.65, 21.5)),
    (1.213, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.54, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.59405, -8.784e-03, 8.7618e-02, -2.2083e-01, 2.5856e-01, -1.4894e-01, 1.2389e-02, 0.0),
    2: (-82.696, -1.5943e-01, 5.2229e-01, -1.2915e+00, 1.9777e+00, -1.785e+00, 6.6414e-01, 0.0),
    4: (-90.0, 1.7719e-01, -9.3398e-01, 3.0303e+00, -5.5185e+00, 5.1752e+00, -1.9611e+00, 0.0),
    5: (-6.0742, -4.5544e-02, 1.1266e-01, 8.6112e-02, -4.07e-01, 4.487e-01, -1.6808e-01, 0.0),
    6: (90.0, -7.9848e-02, -5.7484e-02, 1.3952e-01, -2.373e-01, 1.0687e-01, 0.0, 0.0),
    7: (-7.6827, -8.8381e-02, -6.5143e-03, -6.6283e-02, 7.2578e-02, -2.8827e-02, 1.5074e-03, 0.0),
    8: (-2.4797, -6.2331e-02, 7.8718e-02, -2.0561e-01, 3.4933e-01, -2.2659e-01, 5.8236e-02, -4.3847e-03),
    9: (-2.4082, 4.6551e-02, -1.4347e-01, 1.2639e-01, -1.7075e-02, -1.2671e-02, 4.2063e-03, -3.1221e-04),
    10: (-11.964, 1.3046e-01, -1.6585e-01, 1.0494e-01, -4.4768e-02, 1.1189e-02, -1.4267e-03, 7.1401e-05),
    11: (-1.4435, 2.237e-01, -1.5749e-01, 5.6524e-02, -1.2564e-02, 1.6312e-03, -1.1165e-04, 3.081e-06),
    12: (-5.5383, -2.4168e-02, -6.9285e-02, 4.2372e-02, -1.1853e-02, 1.8191e-03, -1.4585e-04, 4.701e-06),
    13: (-4.226, -6.1336e-02, 6.1296e-04, 3.9786e-03, -1.1202e-03, 1.4963e-04, -9.9997e-06, 2.6132e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627602B2/embodiment-3")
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
