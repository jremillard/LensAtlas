"""US11487089B2/embodiment-3: miniature camera lens, 5 elements, 3.59 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.59 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (2.234, 0.977, (1.545, 56.1)),
    (-5.287, 0.03, None),
    (INF, 0.0, None),
    (5.109, 0.2, (1.669, 19.4)),  # 5
    (2.308, 0.313, None),
    (4.566, 0.259, (1.614, 26)),
    (2.705, 0.031, None),
    (INF, 0.277, None),
    (4.2, 0.424, (1.566, 37.4)),  # 10
    (-3.303, 0.625, None),
    (2.301, 0.374, (1.534, 55.9)),
    (0.934, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.269, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.19692, -6.8476e-02, 3.128e-01, -1.6575e+00, 4.5331e+00, -7.0591e+00, 5.8053e+00, -1.971e+00, 0.0, 0.0),
    3: (2.6629, -1.5187e-01, -5.8257e-03, 8.4239e-02, 6.7335e-01, -1.5669e+00, 1.1105e+00, -2.1792e-01, 0.0, 0.0),
    5: (-13.99, -8.3491e-02, -1.4791e-01, 3.4869e-01, 3.4596e-01, -9.3732e-01, 4.6142e-01, 0.0, 0.0, 0.0),
    6: (-5.9536, 5.7799e-03, 1.4582e-01, -7.2255e-01, 1.5504e+00, -1.4149e+00, 4.8153e-01, 0.0, 0.0, 0.0),
    7: (-17.305, -4.5717e-01, 1.1686e+00, -3.3686e+00, 7.5001e+00, -1.1052e+01, 9.4349e+00, -3.9725e+00, 6.0176e-01, 0.0),
    8: (-16.728, -4.6832e-01, 1.0264e+00, -3.1032e+00, 7.6692e+00, -1.3711e+01, 1.6563e+01, -1.2753e+01, 5.637e+00, -1.073e+00),
    10: (-50.276, 2.4841e-02, -9.8449e-03, -1.6521e-01, 2.5755e-01, -2.8303e-01, 1.9377e-01, -9.0249e-02, 2.9319e-02, -4.4908e-03),
    11: (-2.3615, 2.8774e-02, 1.6748e-01, -3.6262e-01, 4.17e-01, -3.6473e-01, 2.1425e-01, -7.403e-02, 1.3453e-02, -9.9286e-04),
    12: (-27.505, -4.0137e-01, 2.9458e-01, -1.4991e-01, 4.2582e-02, -1.0704e-03, -2.9176e-03, 8.287e-04, -9.5759e-05, 4.1803e-06),
    13: (-5.1408, -2.1731e-01, 1.7307e-01, -1.0377e-01, 4.3422e-02, -1.2642e-02, 2.5116e-03, -3.2465e-04, 2.4534e-05, -8.1674e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487089B2/embodiment-3")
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
