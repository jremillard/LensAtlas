"""US10690886B2/embodiment-1: miniature camera lens, 7 elements, 4.19 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.19 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.43, None),  # 1: stop
    (1.801, 0.662, (1.545, 56)),
    (8.069, 0.035, None),
    (3.248, 0.25, (1.671, 19.3)),
    (2.437, 0.364, None),  # 5
    (-34.463, 0.25, (1.671, 19.3)),
    (21.129, 0.12, None),
    (6.2, 0.489, (1.544, 55.9)),
    (8.882, 0.195, None),
    (4.704, 0.28, (1.584, 28.2)),  # 10
    (3.126, 0.133, None),
    (9.473, 0.595, (1.544, 55.9)),
    (-1.598, 0.416, None),
    (-5.451, 0.35, (1.515, 56.5)),
    (1.625, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.35677, 7.7721e-03, -1.3172e-02, 8.5405e-02, -2.6562e-01, 4.812e-01, -5.2952e-01, 3.4664e-01, -1.2453e-01, 1.8781e-02),
    3: (20.519, -2.6482e-01, 8.4909e-01, -1.8611e+00, 2.8482e+00, -3.0432e+00, 2.206e+00, -1.033e+00, 2.8215e-01, -3.4269e-02),
    4: (-0.65838, -2.8505e-01, 8.231e-01, -1.7109e+00, 2.5658e+00, -2.72e+00, 1.9918e+00, -9.6346e-01, 2.8277e-01, -3.8654e-02),
    5: (-0.94845, -6.7345e-02, 1.2789e-02, 5.4235e-01, -2.2519e+00, 4.7616e+00, -6.0497e+00, 4.662e+00, -2.019e+00, 3.8443e-01),
    6: (10.0, -3.0411e-02, -2.1207e-02, 1.4167e-01, -7.0497e-01, 1.6563e+00, -2.3571e+00, 2.044e+00, -9.6585e-01, 1.9182e-01),
    7: (-87.919, -3.8819e-02, -3.8906e-02, 3.0693e-01, -8.8942e-01, 1.3828e+00, -1.2603e+00, 6.569e-01, -1.4519e-01, -8.9507e-04),
    8: (-38.034, -7.2153e-02, -7.6564e-03, 1.5134e-02, 8.2174e-02, -4.3049e-01, 7.5931e-01, -7.0703e-01, 3.5499e-01, -7.3557e-02),
    9: (-71.69, -7.34e-02, -1.2368e-01, 3.982e-01, -9.4399e-01, 1.3407e+00, -1.2164e+00, 6.9534e-01, -2.2694e-01, 3.2198e-02),
    10: (-0.41045, -1.9738e-01, 1.2943e-01, -2.0435e-01, 3.9604e-01, -6.5733e-01, 6.3037e-01, -3.2791e-01, 8.7654e-02, -9.5525e-03),
    11: (-32.677, -8.8848e-02, -9.8787e-02, 2.0034e-01, -2.0014e-01, 9.713e-02, 2.8824e-03, -2.597e-02, 1.0773e-02, -1.4274e-03),
    12: (9.4302, -2.6481e-02, -7.2453e-02, -1.2564e-02, 1.0518e-01, -1.3069e-01, 1.012e-01, -4.9828e-02, 1.3424e-02, -1.4675e-03),
    13: (-6.3974, -4.0804e-03, -4.8104e-03, -2.8876e-02, 2.7645e-02, -8.0492e-03, 4.3498e-04, 1.7843e-04, -2.712e-05, 7.2411e-07),
    14: (-0.090287, -8.7822e-02, -6.8403e-02, 1.1189e-01, -7.5062e-02, 3.1391e-02, -8.2259e-03, 1.2945e-03, -1.1162e-04, 4.0551e-06),
    15: (-5.1898, -1.4654e-01, 8.9915e-02, -4.4661e-02, 1.6743e-02, -4.6029e-03, 8.8136e-04, -1.1006e-04, 7.9805e-06, -2.5222e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690886B2/embodiment-1")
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
