"""US11156803B2/embodiment-2: miniature camera lens, 6 elements, 4.53 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.53 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.392, None),  # 1: stop
    (1.715, 0.538, (1.545, 56.1)),
    (7.599, 0.171, None),
    (7.709, 0.2, (1.688, 18.7)),
    (3.383, 0.245, None),  # 5
    (INF, 0.09, None),
    (-188.324, 0.569, (1.582, 30.2)),
    (-11.97, 0.236, None),
    (4.371, 0.22, (1.614, 26)),
    (3.404, 0.413, None),  # 10
    (5.375, 0.507, (1.544, 56)),
    (-5.376, 0.959, None),
    (-2.405, 0.415, (1.544, 56)),
    (4.769, 0.2, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.292, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.9488, 4.2919e-02, 4.8449e-02, -1.2429e-01, 1.8411e-01, -1.3111e-01, 3.8573e-02, 0.0, 0.0, 0.0),
    3: (45.138, -3.6948e-02, -2.5556e-03, 9.2711e-02, -1.748e-01, 1.4321e-01, -4.6345e-02, 0.0, 0.0, 0.0),
    4: (-12.601, -7.8017e-02, 1.7531e-01, -1.712e-01, 1.4005e-01, -8.4358e-02, 2.1253e-02, 0.0, 0.0, 0.0),
    5: (3.9295, -6.5674e-02, 1.7832e-01, -1.7129e-01, 1.651e-01, -1.1085e-01, 3.3248e-02, 0.0, 0.0, 0.0),
    7: (90.0, -4.629e-02, -2.6953e-02, 8.7908e-02, -1.0311e-01, 5.789e-02, -1.4978e-02, 0.0, 0.0, 0.0),
    8: (0.0, -9.5632e-02, 2.0864e-03, 9.2124e-02, -1.7485e-01, 1.4675e-01, -6.4268e-02, 1.1029e-02, 0.0, 0.0),
    9: (4.6061, -3.0161e-01, 3.2133e-01, -4.4965e-01, 5.946e-01, -5.3748e-01, 2.874e-01, -8.3709e-02, 1.0219e-02, 0.0),
    10: (-15.776, -2.2248e-01, 2.1321e-01, -1.9661e-01, 1.8418e-01, -1.2458e-01, 4.9543e-02, -1.0251e-02, 8.5126e-04, 0.0),
    11: (-2.6332, -2.0182e-02, -6.8401e-02, 1.0806e-01, -9.2087e-02, 5.0429e-02, -1.8465e-02, 4.2298e-03, -5.3244e-04, 2.7713e-05),
    12: (-24.006, 1.6962e-02, -3.8555e-02, 3.2406e-02, -7.6102e-03, -3.104e-03, 2.2041e-03, -5.2237e-04, 5.7498e-05, -2.4759e-06),
    13: (-0.88282, -7.9995e-02, 3.4817e-02, -1.2891e-03, -1.8329e-03, 5.3235e-04, -7.4732e-05, 6.0146e-06, -2.659e-07, 5.0012e-09),
    14: (-50.004, -5.2333e-02, 1.9074e-02, -4.8328e-03, 8.6905e-04, -1.1966e-04, 1.2269e-05, -8.6097e-07, 3.6784e-08, -7.2389e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-2")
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
