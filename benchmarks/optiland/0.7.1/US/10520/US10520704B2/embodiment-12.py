"""US10520704B2/embodiment-12: miniature camera lens, 6 elements, 4.88 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.88 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.299, 1.2, (1.757, 47.7)),  # 1
    (-7.883, 2.505, None),
    (-3.525, 1.226, (1.671, 19.5)),
    (-10.573, 0.601, None),
    (-17.064, 1.265, (1.671, 19.5)),  # 5
    (-6.471, -0.214, None),
    (INF, 0.537, None),  # 7: stop
    (8.892, 1.164, (1.534, 55.9)),
    (-21.513, 2.488, None),
    (5.258, 3.199, (1.534, 55.9)),  # 10
    (-2.109, 0.266, None),
    (-1.427, 1.863, (1.671, 19.5)),
    (-3.646, 1.2, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.959, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.107, 1.5024e-03, -8.8326e-05, 0.0, 0.0),
    2: (-28.834, 2.6197e-03, -1.3293e-04, 0.0, 0.0),
    3: (-3.9109, -1.6668e-03, 1.9844e-04, 0.0, 0.0),
    4: (2.5543, 3.979e-03, 1.294e-04, 0.0, 0.0),
    5: (20.128, 1.9931e-03, 1.3055e-04, 0.0, 0.0),
    6: (-1.5737, 5.7013e-04, 9.9084e-05, 0.0, 0.0),
    8: (-2.8111, -4.554e-03, 3.5578e-04, -7.0152e-06, 0.0),
    9: (10.758, -6.0893e-03, 4.0626e-04, -5.003e-06, 0.0),
    10: (0.33229, -2.8395e-03, 2.8835e-05, 1.5714e-05, -8.5978e-07),
    11: (-6.9719, -9.3717e-03, 8.7802e-04, -2.2775e-05, -6.1383e-08),
    12: (-3.8211, 3.1338e-03, -9.1677e-04, 9.195e-05, -2.8073e-06),
    13: (-6.574, 1.972e-02, -1.87e-03, 4.8947e-05, 2.1161e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520704B2/embodiment-12")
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
