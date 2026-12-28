"""US10481367B2/embodiment-3: miniature camera lens, 7 elements, 3.89 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.89 / 2.3
HALF_FIELD = 38.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (49.801, 0.2, (1.8052, 25.46)),
    (18.676, 0.102, None),
    (3.117, 0.5, (1.5445, 55.99)),
    (-11.257, 0.03, None),  # 5
    (3.876, 0.289, (1.8052, 25.46)),
    (3.247, 0.388, None),
    (16.638, 0.518, (1.6713, 19.24)),
    (4.52, 0.321, None),
    (-14.764, 1.049, (1.5352, 56.12)),  # 10
    (-1.175, 0.02, None),
    (12.924, 0.589, (1.5352, 56.12)),
    (3.458, 0.25, None),
    (5.9368, 0.563, (1.5352, 56.12)),
    (1.5441, 0.8, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.213, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2409.9, -8.0774e-03, -1.4764e-02, 7.7933e-03, 1.3383e-02, -6.0726e-04, -8.9396e-03, 0.0),
    3: (151.62, -7.1356e-03, 2.8798e-03, 8.4016e-03, 1.5917e-02, 1.6351e-02, -2.1575e-02, 0.0),
    4: (-4.1435, -6.7207e-03, -4.857e-03, -4.1828e-04, 8.4168e-03, 9.2036e-03, -1.1508e-02, 0.0),
    5: (84.792, -6.8042e-02, 5.6237e-03, -8.6076e-03, 1.4449e-03, 7.5493e-04, -6.3651e-03, 2.2147e-03),
    6: (0.0, -3.5413e-03, 1.2367e-03, 4.1613e-03, -8.1635e-03, -3.0015e-03, -7.9213e-04, -9.8633e-04),
    7: (0.0, -4.6286e-03, 7.4097e-03, -1.3554e-03, -3.0499e-03, -4.7524e-03, -8.4909e-04, -3.2385e-04),
    8: (-505.75, -1.1221e-01, -1.357e-02, -7.7661e-03, 1.0602e-02, 7.0457e-03, 2.2778e-04, -2.682e-03),
    9: (8.4352, -7.7391e-02, -5.155e-03, -6.7818e-04, -9.4333e-04, 2.7661e-04, 0.0, 0.0),
    10: (57.858, -5.0075e-03, 1.4054e-02, -9.0754e-03, -1.3973e-04, 4.6024e-04, 0.0, 0.0),
    11: (-2.7431, -6.8035e-02, 2.0665e-02, -2.1596e-03, 4.8355e-04, 0.0, 0.0, 0.0),
    12: (14.684, -1.759e-02, 1.8597e-03, -5.5074e-06, -6.751e-05, 0.0, 0.0, 0.0),
    13: (-2.2206, -3.4584e-03, -1.5871e-04, -1.4692e-05, -2.7034e-06, 0.0, 0.0, 0.0),
    14: (-0.23261, 9.8339e-05, -2.53e-04, -1.2192e-05, 2.2963e-06, 0.0, 0.0, 0.0),
    15: (-5.5214, -1.0674e-02, 1.9979e-03, -2.0937e-04, 8.1256e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10481367B2/embodiment-3")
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
