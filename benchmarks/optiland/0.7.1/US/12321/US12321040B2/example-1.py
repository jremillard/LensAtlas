"""US12321040B2/example-1: miniature camera lens, 6 elements, 4.662 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.662 / 1.61
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.923, 0.808, (1.546, 55.99)),  # 1
    (7.344, 0.084, None),
    (4.798, 0.23, (1.677, 19.238)),  # 3: stop
    (3.01, 0.544, None),
    (98.881, 0.366, (1.546, 55.99)),  # 5
    (-50.756, 0.302, None),
    (11.518, 0.335, (1.677, 19.238)),
    (6.545, 0.42, None),
    (7.192, 0.763, (1.546, 55.99)),
    (-1.614, 0.47, None),  # 10
    (-1.603, 0.3, (1.546, 55.99)),
    (4.762, 0.177, None),
    (INF, 0.21, (1.518, 64.166)),
    (INF, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.02463, 1.052e-02, -3.91e-02, 1.076e-01, -1.6927e-01, 1.6509e-01, -1.0036e-01, 3.674e-02, -7.34e-03, 6e-04),
    2: (-18.82319, -5.804e-02, 8.979e-02, -8.341e-02, 2.806e-02, 3.861e-02, -6.076e-02, 3.741e-02, -1.122e-02, 1.34e-03),
    3: (-24.29553, -7.712e-02, 1.4502e-01, -1.8688e-01, 2.0428e-01, -1.6091e-01, 8.006e-02, -2.048e-02, 1.22e-03, 3.3e-04),
    4: (-2.54715, -2.662e-02, 7.48e-03, 2.9164e-01, -9.6008e-01, 1.72741e+00, -1.88878e+00, 1.25002e+00, -4.6007e-01, 7.263e-02),
    5: (-50.42694, -6.706e-02, 6.705e-02, -2.1308e-01, 2.6468e-01, -1.003e-01, -1.7839e-01, 2.5761e-01, -1.3238e-01, 2.484e-02),
    6: (99.0, -7.657e-02, -6.556e-02, 4.1641e-01, -1.14173e+00, 1.69747e+00, -1.52045e+00, 8.1553e-01, -2.4069e-01, 2.998e-02),
    7: (57.69477, -2.0344e-01, 2.0314e-01, -2.9352e-01, 3.608e-01, -3.5705e-01, 2.4054e-01, -9.984e-02, 2.358e-02, -2.52e-03),
    8: (-11.80172, -1.9136e-01, 1.3606e-01, -6.897e-02, -9.39e-03, 4.078e-02, -3.056e-02, 1.221e-02, -2.59e-03, 2.3e-04),
    9: (-96.73568, -4.917e-02, -1.796e-02, 4.202e-02, -3.452e-02, 1.634e-02, -4.94e-03, 9.4e-04, -1e-04, 0.0),
    10: (-6.33624, -9.923e-02, 6.664e-02, -4.371e-02, 2.499e-02, -1e-02, 2.53e-03, -3.8e-04, 3e-05, 0.0),
    11: (-5.247311983, -4.5677685e-02, 1.0520166e-02, -7.60797e-04, 1.7093e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-0.633607968, -3.669225e-02, 4.884637e-03, -5.02259e-04, 1.9739e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12321040B2/example-1")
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
