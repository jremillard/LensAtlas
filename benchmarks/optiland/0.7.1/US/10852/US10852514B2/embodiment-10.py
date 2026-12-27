"""US10852514B2/embodiment-10: miniature camera lens, 4 elements, 3.74 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 450.0
STOP = 1
EPD = 3.74 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.369, None),  # 1: stop
    (1.617, 0.71, (1.56, 58)),
    (7.97, 0.083, None),
    (13.306, 0.19, (1.68, 18.4)),
    (4.415, 0.177, None),  # 5
    (INF, 0.165, None),
    (INF, 0.518, (1.56, 58)),
    (INF, 0.255, None),
    (-130.538, 0.668, (1.56, 58)),
    (-2.19, 0.887, None),  # 10
    (-2.488, 0.491, (1.56, 58)),
    (3.032, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.191, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.69616, -1.9078e-02, -2.9282e-02, 5.8479e-02, -1.2389e-01, 1.0518e-01, -4.2398e-02, 0.0, 0.0, 0.0),
    3: (34.917, -1.1717e-01, 5.6148e-02, 2.3711e-01, -5.9676e-01, 5.1402e-01, -1.6482e-01, 0.0, 0.0, 0.0),
    4: (22.215, -1.688e-01, 3.4103e-01, -1.6431e-02, -5.9497e-01, 7.1485e-01, -2.6695e-01, 0.0, 0.0, 0.0),
    5: (-6.8458, -6.8543e-02, 2.8502e-01, -9.1783e-02, -1.9824e-01, 5.4416e-02, 3.3371e-01, -2.2108e-01, 0.0, 0.0),
    7: (0.0, -1.4152e-01, -5.7444e-03, 7.2345e-02, -2.4549e-01, 2.7955e-01, -2.3143e-01, 9.1596e-02, 0.0, 0.0),
    8: (0.0, -1.2019e-01, -2.2827e-01, 6.9411e-01, -1.3141e+00, 1.3773e+00, -7.5478e-01, 1.6976e-01, 0.0, 0.0),
    9: (60.0, -7.0037e-02, -1.0636e-01, 7.3456e-02, 6.0668e-02, -3.2099e-01, 4.6266e-01, -3.0441e-01, 9.3847e-02, -1.0913e-02),
    10: (-8.1229, -6.7513e-02, -1.0053e-01, 3.3493e-01, -5.2542e-01, 4.698e-01, -2.3881e-01, 6.8623e-02, -1.0425e-02, 6.5249e-04),
    11: (-0.97374, -1.5269e-01, 7.4803e-02, -4.5197e-03, -8.447e-03, 4.6878e-03, -1.2923e-03, 2.0036e-04, -1.6464e-05, 5.5682e-07),
    12: (-0.094579, -1.5607e-01, 8.3411e-02, -3.8499e-02, 1.3222e-02, -3.1476e-03, 4.8844e-04, -4.658e-05, 2.4704e-06, -5.5817e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 9, 4: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852514B2/embodiment-10")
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
