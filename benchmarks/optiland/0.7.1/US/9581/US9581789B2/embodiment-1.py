"""US9581789B2/embodiment-1: miniature camera lens, 5 elements, 6.07 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.07 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.481, 1.076, (1.544, 55.9)),  # 1
    (-5.535, 0.039, None),
    (INF, 0.076, None),  # 3: stop
    (-3.792, 0.3, (1.639, 23.5)),
    (3.77, 0.257, None),  # 5
    (-453.707, 0.508, (1.639, 23.5)),
    (-4.08, 0.118, None),
    (-3.069, 0.43, (1.544, 55.9)),
    (8.031, 0.555, None),
    (-5.163, 1.247, (1.544, 55.9)),  # 10
    (-6.97, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.772, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.9873, 2.5541e-01, -2.3667e-01, 2.5275e-01, -1.9345e-01, 9.457e-02, -2.1153e-02),
    2: (-80.968, -7.75e-02, 1.3874e-01, -5.4777e-02, -4.6177e-02, 2.6235e-02, 1.9462e-03),
    4: (-23.206, -4.3229e-02, 1.352e-01, 6.3171e-01, -2.4918e+00, 3.4115e+00, -1.7338e+00),
    5: (-14.045, 1.0824e-01, 5.3751e-02, 1.5343e+00, -4.9947e+00, 8.0258e+00, -5.0329e+00),
    6: (-90.0, -9.3787e-02, 3.6266e-01, -4.0357e-01, 8.8277e-01, -6.7334e-01, 0.0),
    7: (-90.0, -3.6485e-01, 1.5094e+00, -3.5943e+00, 4.7787e+00, -2.4502e+00, 0.0),
    8: (-35.655, -1.847e-01, 1.1481e+00, -2.7288e+00, 1.7985e+00, 1.6724e+00, -1.9421e+00),
    9: (-87.165, 2.0722e-01, 1.7686e-01, -9.4692e-01, 1.1989e+00, -6.71e-01, 1.4261e-01),
    10: (-78.356, -3.0083e-02, 6.6145e-02, -5.0095e-02, 9.6423e-03, 9.487e-05, -3.8493e-05),
    11: (-46.529, -2.6346e-02, -1.5986e-02, 1.6605e-02, -8.3533e-03, 1.9654e-03, -2.0119e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-1")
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
