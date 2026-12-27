"""US11156803B2/embodiment-1: miniature camera lens, 6 elements, 4.51 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 4.51 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.455, None),  # 1: stop
    (1.71, 0.648, (1.545, 56.1)),
    (8.051, 0.139, None),
    (7.276, 0.18, (1.669, 19.4)),
    (3.203, 0.254, None),  # 5
    (INF, 0.093, None),
    (-60.684, 0.554, (1.584, 28.2)),
    (-194.932, 0.111, None),
    (3.055, 0.2, (1.614, 26)),
    (3.384, 0.501, None),  # 10
    (5.754, 0.48, (1.544, 56)),
    (-5.798, 0.955, None),
    (-2.391, 0.392, (1.544, 56)),
    (5.66, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.988, 4.841e-02, 1.6113e-02, -2.5045e-02, 2.9633e-02, -1.5396e-02, 3.7779e-03, 0.0, 0.0, 0.0),
    3: (38.953, -4.1036e-02, 7.501e-03, 7.7597e-02, -1.4416e-01, 1.1031e-01, -3.3033e-02, 0.0, 0.0, 0.0),
    4: (-28.437, -8.391e-02, 1.5196e-01, -6.8463e-02, -4.6776e-02, 7.0179e-02, -2.7461e-02, 0.0, 0.0, 0.0),
    5: (2.8789, -5.8574e-02, 1.2305e-01, -5.6366e-03, -1.0768e-01, 1.0925e-01, -3.382e-02, 0.0, 0.0, 0.0),
    7: (-90.0, -2.7663e-02, -2.7758e-02, 2.6372e-02, 3.2355e-03, -2.721e-02, 1.2337e-02, 0.0, 0.0, 0.0),
    8: (0.0, -1.4016e-01, 9.4232e-02, -1.2384e-02, -1.4382e-01, 1.7053e-01, -8.5214e-02, 1.5787e-02, 0.0, 0.0),
    9: (0.82054, -3.3321e-01, 3.4959e-01, -3.6061e-01, 3.8394e-01, -3.7093e-01, 2.3474e-01, -8.2695e-02, 1.2088e-02, 0.0),
    10: (-9.2928, -2.1809e-01, 1.8638e-01, -9.0018e-02, 3.1393e-02, -1.3291e-02, 5.1979e-03, -1.0717e-03, 8.0319e-05, 0.0),
    11: (-0.69746, -1.6822e-02, -5.6125e-02, 8.6019e-02, -7.0908e-02, 3.5436e-02, -1.1216e-02, 2.1731e-03, -2.3176e-04, 1.0321e-05),
    12: (-32.655, 2.0595e-02, -4.5511e-02, 5.2341e-02, -3.0821e-02, 1.0405e-02, -2.151e-03, 2.7151e-04, -1.9313e-05, 5.9512e-07),
    13: (-0.88802, -7.2657e-02, 2.2474e-02, 6.8825e-03, -4.637e-03, 1.0878e-03, -1.4076e-04, 1.0676e-05, -4.4695e-07, 8.0063e-09),
    14: (-62.134, -5.4409e-02, 1.785e-02, -4.3299e-03, 7.8222e-04, -1.0548e-04, 9.0549e-06, -3.9228e-07, 4.615e-09, 9.5538e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-1")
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
