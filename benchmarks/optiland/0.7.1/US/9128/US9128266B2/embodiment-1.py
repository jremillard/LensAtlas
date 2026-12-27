"""US9128266B2/embodiment-1: miniature camera lens, 5 elements, 2.99 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.99 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.002, None),  # 1: stop
    (2.363, 0.337, (1.544, 55.9)),
    (3.39, 0.094, None),
    (2.523, 0.365, (1.544, 55.9)),
    (-102.237, 0.284, None),  # 5
    (-7.028, 0.244, (1.633, 23.4)),
    (5.75, 0.262, None),
    (-2.066, 0.653, (1.544, 55.9)),
    (-1.485, 0.05, None),
    (0.976, 0.616, (1.535, 55.7)),  # 10
    (0.919, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.484, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.3115, -2.5353e-02, -3.4096e-02, -4.488e-01, 1.322e+00, -2.505e+00, 1.5344e+00, -5.5299e-01),
    3: (-10.924, -1.4437e-01, -3.5922e-01, -3.28e-02, 2.4829e-02, 5.3078e-02, -2.9896e-01, -1.045e-01),
    4: (-5.2642, -4.7904e-02, -2.9384e-01, 7.1115e-04, -7.5404e-01, 7.5678e-01, -3.4389e-01, 2.142e-01),
    5: (-20.0, -8.0616e-02, -1.4579e-01, 9.1553e-03, -5.3985e-01, 5.9919e-13, -1.0545e-01, 6.2591e-02),
    6: (28.813, -3.8672e-01, -2.0271e-01, 4.5186e-01, -6.4168e-01, 1.2212e+00, -6.8467e-01, 4.3463e-02),
    7: (-20.0, -2.4157e-01, 2.373e-01, -5.2093e-01, 7.1706e-01, -4.545e-01, 1.1178e-01, 5.1733e-03),
    8: (-19.65, 1.2454e-01, -1.615e-01, 2.3771e-01, -3.7372e-01, 3.4901e-01, -1.7392e-01, 3.5376e-02),
    9: (-0.035674, -1.3662e-01, 3.16e-01, -3.1413e-01, 2.8102e-01, -1.4907e-01, 4.049e-02, -4.1717e-03),
    10: (-4.0207, -5.6617e-02, -2.1733e-02, 2.0623e-02, -5.5628e-03, 6.6392e-04, -2.7418e-05, -4.1103e-07),
    11: (-0.98799, -2.9795e-01, 1.2615e-01, -4.3155e-02, 1.0303e-02, -1.5462e-03, 1.2986e-04, -4.6469e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9128266B2/embodiment-1")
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
