"""US9557530B2/embodiment-7: miniature camera lens, 6 elements, 4.17 mm, f/2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.17 / 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.011, None),  # 1: stop
    (3.908, 0.327, (1.544, 55.9)),
    (3.859, 0.094, None),
    (1.86, 0.277, (1.544, 55.9)),
    (2.774, 0.145, None),  # 5
    (1.654, 0.237, (1.544, 55.9)),
    (1.542, 0.219, None),
    (INF, 1.081, (1.544, 55.9)),
    (-2.736, 0.05, None),
    (-8.132, 0.636, (1.639, 23.5)),  # 10
    (5.743, 0.582, None),
    (1.415, 1.3, (1.535, 55.7)),
    (1.493, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.296, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.73768, -2.0453e-02, 3.5946e-03, -3.0831e-02, 3.4859e-02, -4.0383e-02, 2.0851e-02, 0.0),
    3: (-16.243, -8.4434e-02, -2.8192e-02, 8.9352e-03, 2.5943e-02, -6.2313e-02, 3.733e-02, 0.0),
    4: (-2.5833, -1.0061e-03, -2.7441e-02, -4.4951e-02, -8.8136e-03, 1.3863e-02, -3.3705e-03, 0.0),
    5: (3.3898, -4.9914e-02, 8.8642e-02, -1.7474e-01, 3.6395e-02, 4.6956e-02, -2.3653e-02, 0.0),
    6: (-0.28205, -2.6015e-01, 6.5911e-02, -1.0055e-01, 1.2036e-01, -4.6881e-02, 3.7284e-03, 0.0),
    7: (-6.0331, 3.6866e-02, -1.9942e-01, 2.0758e-01, -1.2447e-01, 4.1671e-02, -7.2131e-03, 0.0),
    8: (0.0, 4.056e-02, -2.5947e-02, 4.1616e-02, -6.3876e-02, 4.1023e-02, -1.3193e-02, 1.5952e-03),
    9: (0.65174, -2.9287e-01, 4.1164e-01, -4.5433e-01, 3.28e-01, -1.3618e-01, 2.8578e-02, -2.1009e-03),
    10: (-1.0, -4.1904e-01, 5.5905e-01, -5.9506e-01, 4.2916e-01, -1.8005e-01, 3.9053e-02, -3.3323e-03),
    11: (-44.78, -2.7979e-01, 2.8999e-01, -2.0777e-01, 9.9426e-02, -2.8408e-02, 4.3736e-03, -2.799e-04),
    12: (-0.76561, -2.1734e-01, 8.5505e-02, -3.0278e-02, 7.4662e-03, -1.1326e-03, 9.3716e-05, -3.2631e-06),
    13: (-1.1821, -1.0157e-01, 2.9242e-02, -5.9688e-03, 7.8787e-04, -6.3466e-05, 2.8078e-06, -5.2149e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557530B2/embodiment-7")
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
