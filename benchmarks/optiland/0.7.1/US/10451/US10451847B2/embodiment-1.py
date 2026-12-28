"""US10451847B2/embodiment-1: miniature camera lens, 7 elements, 4.071 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.071 / 1.78
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.274, None),  # 1: stop
    (2.263, 0.625, (1.7464, 55.29)),
    (5.224, 0.07, None),
    (4.303, 0.253, (1.651, 21.51)),
    (3.187, 0.461, None),  # 5
    (-4.919, 0.215, (1.7726, 21.72)),
    (-6.884, 0.041, None),
    (9.967, 0.528, (1.5441, 56.12)),
    (-20.224, 0.37, None),
    (-25.057, 0.896, (1.5352, 56.12)),  # 10
    (-1.334, 0.033, None),
    (-6.459, 0.339, (1.5855, 29.91)),
    (51.73, 0.392, None),
    (-6.332, 0.308, (1.5352, 56.12)),
    (1.946, 0.5, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.32889, 6.2454e-03, 5.2381e-03, -1.578e-03, 7.2636e-04, 5.7473e-04, -9.6262e-05, -4.2983e-06),
    3: (-57.752, 6.9856e-03, -3.8395e-03, 3.1158e-03, 1.4144e-03, -1.1628e-03, 3.2552e-04, 4.0859e-04),
    4: (-31.035, -2.6165e-02, 1.254e-04, 5.5366e-03, -2.8986e-03, 2.1657e-03, 5.4932e-04, -4.0283e-04),
    5: (-4.5073, -7.3144e-03, -1.04e-02, -2.9337e-04, -3.88e-03, -2.4155e-03, -1.9251e-03, -2.3805e-04),
    6: (15.256, -2.0318e-02, -4.7213e-02, -2.6261e-02, 2.709e-03, 4.1555e-03, -6.1994e-03, 9.386e-03),
    7: (27.705, -1.6404e-02, -3.8151e-02, -1.0721e-03, 7.2121e-03, 4.9236e-03, 1.9907e-03, -6.3659e-04),
    8: (18.788, -5.531e-02, 1.3436e-02, 3.4444e-03, 7.3472e-05, -1.7111e-05, 7.8397e-05, -7.9649e-06),
    9: (96.656, -6.6246e-02, 3.3429e-03, 8.2234e-04, -1.0199e-03, -3.3566e-04, 1.9091e-04, 2.2444e-04),
    10: (-100.0, -3.8586e-02, 6.521e-04, -4.8259e-05, -1.3747e-03, 2.466e-05, 7.2587e-05, 2.3079e-06),
    11: (-3.6579, -3.8632e-02, 1.7839e-02, -8.913e-04, -4.2025e-04, -2.8141e-05, 1.0115e-05, -8.5028e-07),
    12: (3.0671, -1.7899e-02, 1.0436e-03, 5.209e-04, -1.2829e-05, -4.4313e-05, -1.4079e-06, 1.1797e-06),
    13: (-100.0, -6.7909e-03, -8.8157e-05, 6.186e-05, 8.7837e-06, -9.627e-07, -1.9407e-07, 2.2628e-08),
    14: (1.4472, -3.9584e-03, 2.1521e-03, 1.8363e-05, -1.384e-05, -7.1761e-07, 1.3466e-08, 7.0568e-09),
    15: (-10.158, -2.5093e-02, 3.9035e-03, -5.1647e-04, 2.0524e-05, 1.3945e-06, 3.8667e-08, -1.4378e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10451847B2/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
