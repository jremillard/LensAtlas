"""US9383556B2/embodiment-4: miniature camera lens, 4 elements, 5.65 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.65 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.757, 0.768, (1.537, 55.9)),  # 1
    (5.9, 0.247, None),
    (INF, 0.664, None),  # 3: stop
    (-1.532, 0.6, (1.621, 23.5)),
    (-1.589, 0.396, None),  # 5
    (-1.551, 0.664, (1.621, 23.5)),
    (-1.478, 1.256, None),
    (-0.953, 0.691, (1.537, 55.9)),
    (-1.327, 0.4, None),
    (INF, 0.5, (1.51, 64.2)),  # 10
    (INF, 0.572, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.62641, 2.1219e-02, -3.6621e-03, 2.8181e-02, -3.6776e-02, 2.5003e-02, -6.5841e-03, 0.0),
    2: (-27.565, 2.5621e-02, -2.1874e-02, 3.3196e-02, -2.9557e-02, 7.169e-03, 0.0, 0.0),
    4: (0.60598, 6.0224e-02, 8.43e-02, -1.474e-01, 1.4768e-01, -5.4535e-02, 0.0, 0.0),
    5: (-9.1344, -1.2591e-01, 3.019e-01, -3.3297e-01, 2.136e-01, -7.165e-02, 1.0231e-02, 0.0),
    6: (-0.50431, 1.5703e-01, -1.208e-01, 9.4269e-02, -7.1832e-02, 2.832e-02, -3.673e-03, 0.0),
    7: (-6.0418, -1.413e-01, 1.3703e-01, -1.3142e-01, 8.994e-02, -4.0846e-02, 1.0539e-02, -1.1132e-03),
    8: (-2.2109, -6.2925e-03, -1.6125e-02, 1.2052e-02, -2.9833e-03, 3.3701e-04, -1.4639e-05, 0.0),
    9: (-2.6897, -6.7682e-06, -1.0318e-02, 4.0339e-03, -8.089e-04, 1.1232e-04, -1.2426e-05, 7.3372e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9383556B2/embodiment-4")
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
