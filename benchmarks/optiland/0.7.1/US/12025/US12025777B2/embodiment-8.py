"""US12025777B2/embodiment-8: wide-angle lens, 8 elements, 3.47 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.47 / 1.78
HALF_FIELD = 50.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.461, 0.68, (1.566, 37.4)),  # 1
    (-10.231, 0.433, None),
    (INF, -0.159, None),  # 3: stop
    (2.964, 0.512, (1.545, 56.1)),
    (-17.744, 0.035, None),  # 5
    (3.517, 0.25, (1.65, 21.5)),
    (3.418, 0.498, None),
    (-11.351, 0.325, (1.68, 18)),
    (9.328, 0.03, None),
    (10.011, 0.625, (1.544, 56)),  # 10
    (-14.542, 0.276, None),
    (15.66, 0.38, (1.566, 37.4)),
    (10.824, 0.03, None),
    (1.977, 0.426, (1.544, 56)),
    (5.712, 0.627, None),  # 15
    (1.416, 0.436, (1.566, 37.4)),
    (0.909, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (15.582, -6.8788e-03, 4.4351e-03, 4.4148e-05, -1.8196e-04, 8.8033e-05, -1.4045e-05, 0.0, 0.0, 0.0),
    2: (-10.062, -1.12e-02, 1.4641e-02, -4.1458e-03, 2.586e-03, -9.313e-04, 2.7941e-04, 0.0, 0.0, 0.0),
    4: (-0.71176, -1.6883e-02, 7.7346e-03, -1.7664e-02, 2.4638e-02, -1.7154e-02, 6.3238e-03, 0.0, 0.0, 0.0),
    5: (46.646, -1.0877e-01, 1.2442e-01, -1.3656e-01, 1.077e-01, -4.8243e-02, 7.9817e-03, 2.0199e-03, 0.0, 0.0),
    6: (-28.639, 2.1205e-03, -1.3845e-04, 2.8024e-02, -6.47e-02, 7.0682e-02, -3.7335e-02, 7.595e-03, 0.0, 0.0),
    7: (-9.9328, 2.1165e-02, -7.7938e-02, 1.4478e-01, -2.0035e-01, 1.6096e-01, -7.0683e-02, 1.2731e-02, 0.0, 0.0),
    8: (49.694, -7.6273e-02, -9.9727e-03, 1.9562e-02, -1.7794e-02, 7.23e-03, -6.4818e-04, 0.0, 0.0, 0.0),
    9: (-1.329, -5.8659e-02, -2.0715e-02, 5.6084e-02, -3.948e-02, 1.394e-02, -1.9083e-03, 0.0, 0.0, 0.0),
    10: (-52.376, -1.654e-02, -1.2309e-02, 3.2563e-02, -2.1801e-02, 6.3681e-03, -6.6584e-04, 0.0, 0.0, 0.0),
    11: (-1.0, -4.2907e-02, 2.908e-02, -2.8823e-02, 1.0475e-02, 1.1906e-03, -1.7091e-03, 3.2354e-04, 0.0, 0.0),
    12: (7.2189, -2.26e-02, 7.4967e-02, -6.8288e-02, 3.1002e-02, -8.4877e-03, 1.3386e-03, -9.7368e-05, 0.0, 0.0),
    13: (-1.0, -1.2716e-01, 1.0936e-01, -4.7937e-02, 7.2511e-03, 1.3625e-03, -6.9458e-04, 1.02e-04, -5.4408e-06, 0.0),
    14: (-4.0485, 3.0627e-02, -7.216e-04, -1.7997e-02, 6.0631e-03, -1.2326e-03, 2.4564e-04, -3.1693e-05, 1.5922e-06, 0.0),
    15: (-1.2611, 1.1572e-01, -3.843e-02, -1.8001e-02, 1.3403e-02, -3.6276e-03, 5.1685e-04, -3.8667e-05, 1.203e-06, 0.0),
    16: (-7.6272, -1.077e-01, -3.0177e-02, 3.1344e-02, -8.9974e-03, 1.226e-03, -6.4354e-05, -2.8453e-06, 4.981e-07, -1.7075e-08),
    17: (-2.9375, -1.1892e-01, 5.0832e-02, -1.5441e-02, 3.236e-03, -4.6287e-04, 4.4384e-05, -2.7278e-06, 9.7037e-08, -1.517e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12025777B2/embodiment-8")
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
