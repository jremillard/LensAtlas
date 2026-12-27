"""US9250420B2/embodiment-10: miniature camera lens, 5 elements, 2.99 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.99 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.081, None),  # 1: stop
    (1.9, 0.327, (1.544, 55.9)),
    (2.58, 0.202, None),
    (14.629, 0.376, (1.544, 55.9)),
    (-1.71, 0.03, None),  # 5
    (3.763, 0.233, (1.64, 23.3)),
    (1.654, 0.573, None),
    (-1.203, 0.646, (1.544, 55.9)),
    (-0.845, 0.034, None),
    (1.465, 0.512, (1.64, 23.3)),  # 10
    (0.847, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.443, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.3307, -4.7348e-02, -5.5253e-02, -2.3984e-01, 1.6622e-01, -2.215e-01, 0.0, 0.0),
    3: (-18.467, -3.4546e-02, -3.8829e-01, 4.1972e-02, -1.0375e+00, 1.5861e+00, 0.0, 0.0),
    4: (-65.988, -7.1647e-02, -1.1107e+00, 4.6883e+00, -1.5502e+01, 2.4047e+01, -1.2644e+01, 0.0),
    5: (-45.542, -1.0372e+00, 4.1528e+00, -1.2231e+01, 2.0247e+01, -1.6477e+01, 5.2008e+00, 0.0),
    6: (-8.4284, -3.9467e-01, 1.2175e+00, -3.0853e+00, 4.5868e+00, -3.3951e+00, 8.7897e-01, 0.0),
    7: (-1.0366, -3.4675e-01, 6.6259e-01, -1.1371e+00, 1.2324e+00, -7.2194e-01, 1.6638e-01, 0.0),
    8: (-4.9143, -8.677e-02, -2.2387e-01, 8.9307e-01, -9.4054e-01, 4.9727e-01, -1.3803e-01, 1.4812e-02),
    9: (-1.8044, -3.9386e-03, -1.5637e-01, 2.0499e-01, -9.0516e-02, 5.8514e-02, -3.2092e-02, 5.8779e-03),
    10: (-2.6461, -1.9562e-01, 1.3303e-01, -5.62e-02, 1.4578e-02, -2.2606e-03, 1.9699e-04, -7.9878e-06),
    11: (-4.3909, -9.4624e-02, 4.9582e-02, -1.7076e-02, 3.5924e-03, -4.6871e-04, 3.7015e-05, -1.4741e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9250420B2/embodiment-10")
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
