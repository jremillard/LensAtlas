"""US9488807B2/embodiment-8: miniature camera lens, 5 elements, 5.52 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.52 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.73, None),  # 1: stop
    (2.377, 1.473, (1.53, 55.8)),
    (4.318, 0.073, None),
    (2.512, 0.4, (1.634, 23.8)),
    (2.536, 0.725, None),  # 5
    (96.458, 1.673, (1.541, 56)),
    (-81.015, 0.167, None),
    (5.149, 0.867, (1.566, 36.8)),
    (-2.473, 0.265, None),
    (-4.259, 0.265, (1.608, 27.9)),  # 10
    (2.116, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.428, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1008, 1.7e-02, 8.6555e-03, -1.216e-02, 9.804e-03, -4.2791e-03, 9.7885e-04, -9.1589e-05),
    3: (2.4614, -2.1923e-01, 2.2811e-01, -1.5328e-01, 6.3614e-02, -1.5134e-02, 1.5882e-03, -2.1582e-05),
    4: (-11.35, -1.666e-01, 1.2095e-01, -1.3759e-02, -4.3239e-02, 3.2835e-02, -1.0083e-02, 1.1633e-03),
    5: (-19.84, 6.3579e-02, -1.5519e-01, 2.3416e-01, -2.0149e-01, 1.0152e-01, -2.7589e-02, 3.1668e-03),
    6: (-90.0, -2.2612e-02, 6.3921e-03, -1.0998e-02, 1.1217e-02, -6.6512e-03, 2.1339e-03, -2.5533e-04),
    7: (90.0, -7.8315e-02, 9.1798e-03, 3.1283e-03, -1.9429e-03, 5.5527e-04, -9.8921e-05, 1.1447e-05),
    8: (-39.089, -1.5534e-02, -6.4546e-03, -1.9506e-03, 1.6028e-03, -8.8235e-04, 2.4871e-04, -2.3105e-05),
    9: (-16.115, 6.1255e-02, -7.5242e-03, -6.3847e-03, 2.8854e-03, -5.2722e-04, 4.6462e-05, -1.6279e-06),
    10: (-82.829, -3.4972e-02, 1.9804e-03, 5.8178e-03, -1.9736e-03, 2.8565e-04, -1.9988e-05, 5.5228e-07),
    11: (-0.54542, -1.286e-01, 4.4359e-02, -1.2954e-02, 2.4996e-03, -2.9633e-04, 1.9651e-05, -5.6711e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488807B2/embodiment-8")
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
