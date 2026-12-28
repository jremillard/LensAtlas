"""US10386611B2/embodiment-2: miniature camera lens, 7 elements, 3.803 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.803 / 2.2
HALF_FIELD = 38.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.07, None),  # 1: stop
    (42.356, 0.217, (1.6713, 19.24)),
    (15.8871, 0.029, None),
    (3.1257, 0.562, (1.8042, 46.5)),
    (-9.5853, 0.03, None),  # 5
    (8.9763, 0.217, (1.6713, 19.24)),
    (4.1577, 0.621, None),
    (9.885, 0.32, (1.6713, 19.24)),
    (5.1338, 0.14, None),
    (-4.135, 0.918, (1.5352, 56.09)),  # 10
    (-0.9315, 0.03, None),
    (-3.2051, 0.209, (1.8042, 46.5)),
    (-14.3414, 0.03, None),
    (3.665, 0.766, (1.5352, 56.09)),
    (1.1381, 0.53, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (99.001, -9.9318e-02, 1.7136e-02, 4.2085e-02, -8.7593e-02, 2.6296e-01, -3.2715e-01, 1.349e-01),
    3: (-55.033, -1.8956e-01, 1.9101e-01, -1.9678e-01, 4.4094e-01, -5.489e-01, 3.1677e-01, -7.2655e-02),
    4: (-18.232, 1.4048e-03, 7.1843e-03, 6.0348e-03, -3.7388e-03, -1.2854e-02, 1.4255e-02, -1.4358e-02),
    5: (-99.392, -1.6453e-02, -2.7327e-01, 4.4982e-01, -3.5007e-01, 2.0262e-01, -1.3416e-01, 4.3592e-02),
    6: (0.0, -6.2795e-02, -2.7586e-01, 5.6585e-01, -4.5559e-01, 2.8479e-01, -2.2268e-01, 8.4274e-02),
    7: (0.0, -7.8569e-02, -2.4594e-02, 7.5069e-02, -8.3068e-02, 6.4182e-02, -6.0606e-02, 2.38e-02),
    8: (43.486, -1.5927e-01, -9.721e-03, -3.035e-02, 2.1187e-02, 1.7594e-02, -3.5873e-02, 1.6165e-02),
    9: (5.8143, -1.2797e-01, 9.2693e-03, 2.0191e-03, 1.1596e-03, 2.7887e-03, -4.6845e-04, 1.9088e-04),
    10: (3.741, 1.4618e-02, 2.3921e-02, -7.7711e-03, -2.5866e-05, 8.359e-04, -1.9303e-05, -1.0165e-04),
    11: (-3.5821, -6.3808e-02, 3.2339e-02, -8.0317e-04, -4.8449e-04, -1.0075e-04, -1.6274e-05, 2.0522e-06),
    12: (-57.426, -4.3083e-02, 8.4821e-04, 3.7306e-04, -7.4981e-05, 1.205e-04, 1.975e-05, -4.756e-06),
    13: (36.437, -1.023e-02, 7.0894e-04, 8.6547e-05, 2.6235e-05, 5.4852e-06, 5.84e-07, 1.3898e-07),
    14: (-99.405, -1.6509e-03, -8.7615e-04, 4.5394e-05, 1.5672e-05, 1.3687e-06, -1.6163e-08, -5.4454e-08),
    15: (-7.2637, -2.182e-02, 3.3673e-03, -3.196e-04, -2.9101e-06, 9.7771e-07, 1.819e-07, -1.8928e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10386611B2/embodiment-2")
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
