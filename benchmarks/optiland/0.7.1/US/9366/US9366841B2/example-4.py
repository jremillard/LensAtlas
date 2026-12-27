"""US9366841B2/example-4: miniature camera lens, 6 elements, 4.04 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.04 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.199, 0.779, (1.535, 56.1)),  # 1
    (-6.189, -0.025, None),
    (INF, 0.05, None),  # 3: stop
    (2.689, 0.32, (1.6355, 24)),
    (1.262, 0.299, None),  # 5
    (5.128, 0.511, (1.535, 56.1)),
    (-8.502, 0.335, None),
    (-1.242, 0.32, (1.6142, 26)),
    (-2.587, 0.025, None),
    (3.89, 0.525, (1.535, 56.1)),  # 10
    (-2.019, 0.405, None),
    (-11.016, 0.596, (1.535, 56.1)),
    (2.423, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.547, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.01124, -4.401e-04, 1.42e-02, -2.08e-02, 1.444e-02, -1.066e-03, -2.248e-03, 0.0),
    2: (-248.2, 4.37e-02, -1.229e-02, 1.493e-02, -5.074e-02, 3.718e-02, -1.202e-02, 0.0),
    4: (-8.863, -9.672e-04, 1.48e-03, 5.133e-02, -1.195e-01, -9.295e-03, 1.252e-01, -7.653e-02),
    5: (-5.543, 4.95e-02, -7.857e-03, -2.161e-02, -5.836e-04, -2.489e-03, -8.496e-03, -1.298e-03),
    6: (-9.334, -2.684e-02, -3.815e-03, -5.982e-03, 1.708e-03, -1.119e-02, 4.147e-02, -3.25e-02),
    7: (-29.28, -4.035e-02, -3.454e-03, -6.219e-02, 4.593e-02, -2.243e-03, -1.296e-02, -6.031e-03),
    8: (0.2439, 2.058e-01, -9.988e-02, 8.197e-02, 1.409e-01, -1.809e-01, 6.322e-02, 0.0),
    9: (0.2831, -1.309e-01, 8.644e-02, 7.415e-03, -2.02e-04, -7.082e-03, 0.0, 0.0),
    10: (-52.45, -9.165e-02, 3.48e-02, -2.605e-02, -2.253e-04, -6.047e-05, 0.0, 0.0),
    11: (-8.364, 8.44e-02, -4.622e-02, -2.391e-04, 1.717e-03, 2.658e-07, 0.0, 0.0),
    12: (3.347, 9.551e-03, 8.061e-05, 1.356e-06, 3.115e-05, -6.982e-06, 1.049e-08, -1.186e-09),
    13: (-13.62, -2.176e-02, 3.296e-03, -6.541e-04, 6.974e-05, 1.396e-07, 2.866e-08, -7.799e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366841B2/example-4")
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
